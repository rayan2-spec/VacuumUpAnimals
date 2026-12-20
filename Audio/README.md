# The pocket orchestra

Eleven original sound effects for Vacuum Up Animals. All are 48 kHz, 16-bit mono PCM WAV files. They were synthesized from oscillators, tuned noise and envelopes. No external samples or game recordings are used. Each file is ready to audition locally. Studio still needs approved audio asset IDs with permission for the target experience.

## What you hear

The separate 12.8-second stereo preview stages two rescues. Times are illustrative. Drive the real sounds from game events.

| Preview time, seconds | File | Trigger and mix |
| --- | --- | --- |
| 0.18 | Chick.wav | A chick answers from a hedge. Play sparingly, with a creature-volume slider. |
| 0.80 | Puff.wav | Short reverse burst. Let the air tail continue as control returns. |
| 1.35 | Purr.wav | Loop once per active local nozzle. Fade in over 100 ms and out over 160 ms. |
| 1.98 | Catch-D5.wav | First confirmed catch. Play it close and clear. |
| 2.48 | Catch-Fs5.wav | Second catch in a chain. Fs means F sharp. |
| 2.92 | Catch-A5.wav | Third catch. Cap the pitch here and group rapid extra arrivals. |
| 3.51 | Full.wav | Two descending notes on the transition to full. Show the home icon as well. |
| 4.27 | Tube.wav | Pan gently along the home tube as the group passes. |
| 5.11 | Reunion.wav | Family reunion. Reserve this melody for a meaningful completion. |
| 6.36 | Chick.wav | A quieter answer from the pen. |
| 7.35 | Button.wav | One muted click on a deliberate shop action. |
| 7.70 | Upgrade.wav | Successful equip after server confirmation. |
| 8.76–12.80 | Repeat sequence | A faster second chain, tube ride and reunion. |

## Studio handoff

1. Audition on headphones and a phone speaker. Start with the motor around 70% of the catch gain, the chick quieter, and remote players' effects significantly lower. Duck the motor when several animals arrive. Mute cues individually for comparison.
2. Import the eleven mono WAVs manually under the intended asset owner. After moderation, map each approved ID in one audio configuration module and verify in a private playtest. Leave missing cues silent. Never guess IDs. Keep the stereo preview outside the game.
3. Test the four-second Purr loop after platform encoding for 30 seconds. Bind fade-out to input release, menu open, full tank, reset, focus loss and unequip. Cap the number of simultaneous sounds. Pair each important cue with a visible change, so the game works muted.
4. The optional synth.py source only regenerates audio. To customize, copy it into an empty scratch folder two levels below a writable working folder. Running it with Python 3, NumPy and SciPy writes the eleven WAVs beside the script and the preview two levels up, replacing files with matching names. Studio does not need this script.
