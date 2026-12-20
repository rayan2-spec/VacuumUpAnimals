"""Rebuild the Vacuum Up Animals cues. Requires Python 3, NumPy and SciPy.
Run from a scratch copy. Overwrites sibling WAVs and writes the preview two levels up.
All sound is generated mathematically from oscillators and seeded noise."""
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from scipy import signal
DIR=Path(__file__).resolve().parent
sr=48000
tau=np.pi*2
rng=np.random.default_rng(122619)
note=lambda n:440*2**((n-69)/12)
time=lambda seconds:np.arange(round(seconds*sr))/sr
db=lambda v:10**(v/20)
norm=lambda w:w/max(1e-9,np.abs(w).max())
def osc(hz,phase=0):return np.sin(phase+tau*np.cumsum(hz)/sr)
def bell(t,c,r):return np.exp(-0.5*((t-c)/r)**2)
def ramp(t):return (1-np.cos(np.pi*np.clip(t,0,1)))/2
def edge(t,a=.002,b=.026):return ramp(t/a)*ramp((t[-1]-t)/b)
def burst(t,a=.003,d=.066):return (1-np.exp(-t/a))*np.exp(-t/d)
def air(t,lo,hi):
    # FFT mask on a circular buffer. The loop and its derivative meet at the seam.
    f=np.fft.rfftfreq(t.size,1/sr)
    mask=ramp((f-lo*.55)/(lo*.45))*ramp((hi*1.5-f)/(hi*.5))
    x=np.fft.irfft(np.fft.rfft(rng.standard_normal(t.size))*mask,n=t.size)
    return x/x.std()
def put(x,y,s,g=1):
    i=round(s*sr); n=min(len(x)-i,len(y))
    x[i:i+n]+=y[:n]*g
def write(path,x):
    assert np.isfinite(x).all() and np.max(abs(x))<.95
    wavfile.write(path,sr,np.rint(x*32767).astype('<i2'))
bank={}
def asset(name,x,level,loop=False):
    if not loop:
        x=signal.sosfilt(signal.butter(2,115,btype='highpass',fs=sr,output='sos'),x)*edge(np.arange(len(x))/sr,.0005,.012)
    bank[name]=y=norm(x)*db(level)
    write(DIR/(name+'.wav'),y)
def wood(n,length=.4,decay=.092,soft=.3):
    t=time(length); f=note(n)
    a=tau*f*t+.11*(1-np.exp(-t/.006))
    x=(np.sin(a)+.22*np.sin(2.002*a)*np.exp(-t/.045)+.09*np.sin(3.012*a)*np.exp(-t/.025))*burst(t,.004,decay)
    x+=soft*(.4*np.sin(1.004*a+.23)+.33*np.sin(.998*a))*burst(t,.017,decay*1.4)
    x+=.17*np.sin(2.71*a+.3)*burst(t,.002,.011)
    x+=.045*air(t,600,2000)*burst(t,.002,.01)
    return x*edge(t,.001,.049)
# Air motor. Four seconds, whole cycles. Subtle purring sidebands soften the steady motor.
t=time(4)
a=tau*146.75*t+.37*np.sin(tau*1.25*t)+.20*np.sin(tau*2.75*t)
breath=.95+.04*np.sin(tau*.5*t)+.025*np.sin(tau*1.75*t)
wobble=1+.14*np.sin(tau*22.5*t+.3*np.sin(tau*t))
motor=(.255*np.sin(a)+.121*np.sin(2*a+.15)+.062*np.sin(3*a)+.033*np.sin(5*a))*wobble
wind=.2*air(t,200,535)+.092*air(t,450,1230)+.053*air(t,750,2070)+.016*air(t,1470,4160)
x=(wind*(.95+.07*np.sin(tau*4.5*t))+motor)*breath
x=np.tanh(.79*x)
assert abs(x[-1]-x[0])<np.quantile(abs(np.diff(x)),.99)
asset('Purr',x,-11,True)
# Puff. Soft bellows thump and lifted airy tail.
t=time(.525)
x=(.64*air(t,220,490)+.34*air(t,450,1100)+.125*air(t,900,2350))*burst(t,.015,.095)
x+=.42*osc(197+290*np.exp(-t/.021))*burst(t,.007,.068)
x+=.12*osc(298+248*ramp(t/.19))*bell(t,.11,.045)
x+=.07*air(t,850,3200)*bell(t,.164,.053)
asset('Puff',x,-6.5)
# Round upward bottle pop, soft tuned finish.
for n,title in [(74,'D5'),(78,'Fs5'),(81,'A5')]:
    t=time(.337)
    f=note(n)
    a=tau*np.cumsum(f*(1-.64*np.exp(-t/.017)+.028*bell(t,.057,.018)))/sr
    x=(np.sin(a)+.165*np.sin(a*2)*np.exp(-t/.04))*burst(t,.0035,.058)
    x+=.58*osc(242+118*np.exp(-t/.009))*burst(t,.002,.019)
    x+=.105*air(t,340,1200)*burst(t,.003,.023)
    x+=.19*wood(n,.337,.075)*ramp(t/.061)
    asset('Catch-'+title,x,-7-(n-74)*.20)
# Curved air whistle with two passing couplers and a cushioned landing.
t=time(.93)
x=.26*bell(t,.36,.16)*air(t,440,1900)+.34*bell(t,.52,.14)*air(t,190,610)
x+=.086*bell(t,.36,.14)*air(t,1800,4100)
glide=235+495*ramp(t/.445)-343*ramp((t-.42)/.318)
x+=.46*osc(glide)*bell(t,.39,.154)+.12*osc(glide*1.501)*bell(t,.42,.11)
for n,s in [(62,.16),(69,.375),(62,.687)]:put(x,wood(n,.235,.048),s,.64)
asset('Tube',x,-7.5)
# Arrival: call, answer, then a warm D chord.
t=time(1.873); x=np.zeros_like(t)
for s,n,g in [(0,62,.72),(0,74,.94),(.154,78,.86),(.31,81,.83),(.466,83,.76),
              (.711,62,.65),(.731,69,.59),(.747,78,.49),(.767,86,.78),(.963,81,.24),(1.063,86,.17)]:
    put(x,wood(n,.805,.103 if s<.65 else .195,.58),s,g)
for s,g in [(.094,.105),(.183,.054)]:put(x,x.copy(),s,g)
asset('Reunion',x,-6.4)
# Controls
t=time(.14)
x=.64*wood(76,.14,.023)+.47*wood(64,.14,.019)+.155*air(t,630,2880)*burst(t,.0015,.009)
asset('Button',x,-11)
t=time(.756);x=np.zeros_like(t)
for s,n,g in [(0,66,.55),(.072,69,.84),(.146,74,.72),(.246,78,.76),(.272,69,.53)]:
    put(x,wood(n,.456,.074),s,g)
x+=.078*air(t,560,2260)*bell(t,.156,.064)
asset('Upgrade',x,-7.5)
# Chick peeps made from pairs of sine glides.
t=time(.46);x=np.zeros_like(t)
for start,base,length in [(0,970,.148),(.186,1125,.184)]:
    t2=time(length)
    y=osc(base*(.94+.29*bell(t2,length*.44,length*.219)-.12*ramp(t2/length)))
    y+=.046*air(t2,420,2230)
    put(x,y*bell(t2,length*.475,length*.19)*edge(t2,.012,.029),start,.73 if start else 1)
asset('Chick',x,-13)
t=time(.431); x=.76*wood(69,.431,.053)
put(x,wood(66,.289,.065),.116,.9)
asset('Full',x,-9)
# Short stereo demonstration. Cue gains are tuned for a desk listen.
t=time(12.8)
scene=np.zeros((len(t),2))
def play(y,s,p=0,g=1):
    if isinstance(y,str):y=bank[y]
    put(scene[:,0],y,s,g*np.cos((p+1)*np.pi/4))
    put(scene[:,1],y,s,g*np.sin((p+1)*np.pi/4))
def run(s,length):
    tt=time(length);loop=np.resize(bank['Purr'],len(tt))
    play(loop*edge(tt,.099,.178),s,0,.72)
def shoot(s):
    tt=time(.93)
    p=.52*np.sin(tau*tt/.93-.64)
    for c,k in enumerate([1,-1]):put(scene[:,c],bank['Tube']*np.cos((k*p+1)*np.pi/4),s,.933)
play('Chick',.18,-.35)
play('Puff',.795,-.16)
run(1.35,2.66)
for s,f,p in [(1.98,'D5',-.215),(2.48,'Fs5',.197),(2.92,'A5',-.147)]:play('Catch-'+f,s,p)
play('Full',3.51)
shoot(4.27)
play('Reunion',5.11)
play('Chick',6.358,.249,.792)
play('Button',7.35)
play('Upgrade',7.7)
play('Puff',8.756,.12)
run(9.169,1.313)
for i,f in enumerate(['D5','Fs5','A5']):play('Catch-'+f,9.52+i*.206,(i-1)*.3)
shoot(10.35)
play('Reunion',11.14,0,.913)
scene=norm(scene*edge(t,.06,.201)[:,None])*db(-2)
write(DIR.parents[1]/'Vacuum-Sound-Preview.wav',scene)
