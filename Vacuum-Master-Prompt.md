# Vacuum Up Animals

**Master build prompt for local Codex · Roblox Studio · Design 01 · 19 December 2026**

> **Assignment** — Build the first playable version of an original, mobile-first Roblox collection game in which a player can puff open a hiding spot, sweep a whole family into a transparent backpack in one motion, then watch the family ride a clear pipe into a home the player built. The home remembers who lives there. The animals’ behavior tells the player what to try next.

## 01 • Read this first

Act as the Roblox gameplay lead, Luau engineer, environment artist, UX designer, audio implementer and test lead. Take responsibility for the result on screen and in motion. In this run, **build and verify Milestone A in the connected Studio place**. Sections describing B through D are future design constraints. Keep those features out of A. Stop after A with a playable review build and evidence. If this brief is being read for a review-only task, respect that narrower instruction.

1. Read the local project instructions and inspect the existing work. Call `list_roblox_studios`. Match **PlaceId 100927498950635** and **GameId / UniverseId 10791073550** for **Vacuum Up Animals**. Use the returned current `studio_id` on every call. Recheck after a reconnect. If either numeric identity conflicts, there is no unambiguous match, or the intended place is unavailable, make no Studio edits. Report the problem and do only independent local work. Never touch Delivery Chaos.
2. Inspect Edit mode, Workspace, Lighting, services, camera, existing scripts, packages, active sync, local files and current changes. The last report described a clean baseplate. Treat live state as authoritative. Record a screenshot and a recoverable pre-change version or local backup first. Do not publish, change access, migrate ownership, upload assets, buy anything, enable production services or install plugins during this run.
3. Inventory tools actually available. When present, read `Reference/Meadow.png`, `Audio/README.md` and `Research/Findings.md`. The image sets form, color and scale. It is concept art. The first tank holds three total even though the illustration shows an extra chick. Use original models, code, typography, sounds and layouts. No external experience exports, copied interfaces, ripped audio, unknown Toolbox scripts or arbitrary asset IDs.
4. Choose one writer per script. Use current Script Sync mappings if verified. With no mapping, implement in Studio through MCP and provide local source snapshots clearly marked as exports. Preserve unrelated files. Put generated instances under named folders, give them stable IDs and make construction repeatable. Test that running setup twice does not duplicate anything. Keep authoring work out of runtime loops.
5. Send a brief plan, then implement. At each review point play, inspect captures and output, correct obvious defects and repeat. A list of objects in Explorer does not establish a finished scene. If a tool is unavailable, state exactly what could not be verified. Never invent a passed test or a performance number.

## 02 • The story players discover

The breeze that usually turns the hillside nursery’s pinwheels has blown its little residents across the valley. Three chicks are hiding under the same crunchy leaves. A hen is waiting at an empty nest. The keeper’s old blower has two settings. A short puff opens hiding places. A gentle inward current lets willing animals float home. The first family restarts one tiny pinwheel. Reunite the four meadow families and the big windmill wakes up, carrying a cloud of petals over the stream and revealing the route to the next valley.

Call the starting plot **Breezeburrow** in design notes. In the interface it is simply **Home**. The tool is the **Breeze Pack**. The field guide is **Album**. The one soft currency is **Coins**. The workshop is **Gear**. Keep those words identical across screens.

The first scene is playable immediately. Show the empty nest, hen, rustling leaves and an orange feather tumbling across the path. Never make the player sit through a lore screen. The first reunion explains why the machine exists. On a later visit the hen walks toward the fence when the player passes. At the end of the meadow the chicks run behind the player in a little parade. Let a returning player see evidence of their own work before asking them to do anything.

**What players should say to a friend** — “Watch this. I can get all three with one sweep. Now look where they go.”

**The three promises**

- **Control.** A small adjustment to aim has a visible consequence. Players learn to line up several catches. Stronger gear changes the shape of the task.
- **Affection.** Animals hop aboard, blink through the tank window and land safely. No panic, violent stretching, waste disposal cues or sad deprivation while the player is away.
- **Ownership.** Every important unlock changes the home silhouette, animal behavior or usable tool. A viewer can tell which plot has a thriving home without reading the owner's balance.

## 03 • Opening minute, beat by beat

Times are targets to test with strangers. Trigger each beat from player state. Never advance the lesson just because a timer elapsed.

| Time | What the player does | What the game does |
|---|---|---|
| 0–3 s | Looks toward a nearby leaf pile | Spawn on the path, pack worn, home visible off one shoulder. Clear input as soon as the character is ready. Show one short hint, “Puff the leaves”. |
| 3–7 s | Taps Puff | Orange leaves arc aside, three chicks peek out in sequence. The closest takes a step forward. A narrow outline transfers to the pack button. |
| 7–14 s | Holds Sweep and pans slightly | The three chicks tilt, hop, surf in a curved line and arrive to three ascending notes. The hose flexes, three pips fill, the tank window shows faces. |
| 14–22 s | Walks toward the waiting hen | A tiny wind ribbon leads to the owner’s pad. Walking onto the pad deposits any load automatically. Show “Home • 9 studs” only while useful. |
| 22–28 s | Sees the family travel through the pipe | Three soft impacts, a nest springs open, the pinwheel turns and a chick tries to sit on the hen’s head. The reward appears at the nest. Keep the player moving. |
| 28–45 s | Visits Gear at the path edge | Demonstrate the wider nozzle on three moving ribbons. Show the original and new sweep angles and cost. Let a player leave freely. |
| 45–60 s | Tries the wider arc | A nearby fan of three chicks is now catchable from one marker without turning. The player can still complete it with the old nozzle by panning. |

**Assisted recovery.** If the player starts with Sweep, lift two leaves and expose the Puff prompt beside the pile. After two attempts or six seconds holding on that pile, perform one assisted puff and resume sweeping. Record assistance separately. If a player walks away, move the discreet marker to the screen edge. If they return early with one animal, deposit it and show “1 of 3 home”. Persist the partial count within the session. If the camera faces the wrong way, offer a Home marker, never seize the camera.

**Starter guarantee.** Each player sees a personal opening cluster. It cannot be taken by others. Three distinct starter IDs, one register per ID. When the player gets separated, call any outstanding starter chicks back to the open leaf pile. No duplicated rewards. After family completion, populate that space with a normal replayable cluster.

## 04 • Controls and the feel of air

| Intent | Desktop | Touch | Gamepad |
|---|---|---|---|
| Sweep | Hold left mouse | Hold large nozzle button, drag to steer or use center assist | Hold RT |
| Puff | Q | Smaller fan button above Sweep | LT |
| Aim | Mouse ray through cursor in field, center in locked view | Camera center plus soft assist, optional drag offset | Right stick plus center assist |
| Interact | E near Gear or a sign | Tap labeled prompt | X |
| Close | Escape where available or visible close | Large close button | B |
| Home trail | H or tap house | Tap house | D-pad down |

Preserve normal movement, jump, camera zoom and Roblox menus. Never consume chat input. Keep action controls clear of the default jump, thumbstick, system cutouts and top bar. Support left-handed layout and a tap-to-toggle alternative. Distinguish a tap on a menu from a sweep. On focus loss, modal open, death, tool removal, device switch, full tank or input cancellation, terminate both local and server sweep. Require a fresh press on return.

**Start with these tunable values.** Store them once in configuration. Use seconds, studs and full cone angle consistently.

- Reach 16 studs, initial full cone 36°, upgraded 60°. Full angle means compare against the half-angle. Use up to 2 studs of edge forgiveness for small animals, with line of sight from a plausible nozzle position. Assist is strongest on a nearby visible candidate and never steers through a fence. Prefer a stable target over a marginally closer new one.
- Press starts the local fan and light in the same rendered frame. Gear intake ramps over 100 ms. Active air bends short grass in a narrow strip toward the nozzle. Releasing decays the ribbon over 120 ms. No full-screen wind texture.
- A visible chick leans at 0.08 s, lifts after about 0.22 s of continuous valid aim and flies for 0.36–0.50 s. When three qualify, launch them roughly 0.15 s apart so two or three are airborne together. Fly along a locally rendered curve with slight lateral drift, one playful turn and a gentle upright finish. No ragdoll physics. The server decides capture before the client celebrates.
- Maintain separate accumulation for each qualified target. A 0.12 s grace period prevents edge jitter. Decay incomplete progress over roughly 0.25 s. A committed animal completes its ride even if input ends. Stop finding new targets when the last seat is reserved. Do not reserve more seats than the tank has.
- Puff reaches 12 studs over a 65° fan, lasts 0.22 s, recovers in 0.70 s. It clears hiding places, turns small pinwheels and loosens stuck objects. It never empties inventory, affects another avatar or knocks a player’s catch away. Starter pile is 8–10 studs ahead. Keep a revealed starter pile open until resolved.
- The third capture completes a D–F♯–A chord. The resolving D belongs to the family arriving home. A deliberate quick turn can catch three without releasing Sweep. No timed multiplier is lost for taking a break.
- Default camera is a familiar third-person camera. On aim, ease the nozzle away from the exact center of the screen. Limit optional FOV shift to 2° over 0.18 s. No camera override for a catch, UI close, spawn or reunion. Restore offsets on every exit. Reduced motion removes zoom, shake, orbit and screen-space wind.

### Why four animals can carry the first release

A species earns its place by changing the player’s input, the sound, the silhouette and what happens at home. A includes the chick. B adds the other three. No reskin counts as a new species.

| Species | Field puzzle | Motion and sound | Home reward |
|---|---|---|---|
| Butter chick | Puff leaves, sweep a triangle of three | Tiny hop, wings out, bright soft chirrup | Hen and nest, occasional head-perch gag |
| Cloud rabbit | Puff a dandelion to mark two connected burrows, sweep as the group emerges | Feet trail, ears lag behind, soft brush rhythm | Burrow arch and synchronized hops |
| Marmalade cat | Turn a yarn wheel with air. Follow the rolling spool to the cats | Curl into a donut, slow blink, muted wooden trill | Sun shelf, stretch, chase the moving sun patch |
| Puddle duck | Puff a weathervane to rotate a floating lily path, sweep three ducks across the water | Feet paddle in air, quiet hollow plop | Pond, line of ducklings and rippling wakes |

Give all puzzles a solo solution and a second, accessible one-button assisted route. A nearby player can help turn a wheel without consuming the encounter. Each family requires three delivered members of that species across any number of trips. A unique coat is a field-guide discovery. It never blocks a family.

## 05 • Map and sanctuary

**Build for a six-player server.** A starts with a polished playable wedge for each player and a central path. Reuse one home prefab with six distinct plot IDs and subtle banner patterns. No need to sculpt six separate maps. Assign the first free plot on join. A disconnected player's slot is cleared after pending deliveries are resolved. Fail gracefully without granting somebody else's plot if capacity is exceeded.

- Initial layout in studs. Put the central windmill at the origin. Place six home gates on a 72-stud radius, spaced 60° apart, facing inward. Each home spans about 42 wide by 34 deep extending outwards. Keep paths 10–12 wide. Local home coordinates use the pad as zero and positive forward toward the shared field. Spawn 7 studs forward, leaves at 16, upgrade fan at 21 and workshop 8 to the side of the pad. Face slightly across the gate so the pipe remains visible. Test actual framing on a wide phone. Adjust the composition if the math hides the destination.
- The pad and its server trigger use the same footprint, initially an 8-stud diameter disk with vertical tolerance for a jump. The pad lights only for its owner. Accept stepping onto it or arriving already inside with newly confirmed cargo. Multiple body parts touching do not duplicate delivery. At a friend’s gate, show a small route to your own home.
- A transparent pipe begins at the pad, turns in a single broad arch and lands by a nest within 11 studs. Two amber bands and a faint traveling highlight define its shape. Avoid stacked transparent cylinders. Use one curved path for animal travel and tube art. Budget 0.85 s for the first ride with 0.13 s spacing. Keep the landing visible above the fence. Repeated ordinary deliveries use a shorter animation.
- Surround the central paths with curved banks, one stream, an easy bridge, a homemade pinwheel and an unmistakable view across to another player. Leave room for B’s three habitats. Keep decorative foliage outside sight lines. A cliff edge or stream bend closes unfinished paths naturally. No rows of locked doors.
- A showcase perch by the path features one favorite. A visitor can pet the animal and see a wave. Visitors cannot spend, change residents, alter decor or collect income. Visitors see public display state only. Offer five snap points for the first decorations in B. Preview, rotate, confirm and undo work on touch.
- A family adds one permanent home display and starts generating income. Limit the detailed animated population near one house to four family groups, with idle detail reduced by distance. Later residents live in the album until displayed. Players can feature any appearance without sacrificing earnings.

### The first ten minutes and the first return

**Minute 1** — finish the chick family, buy a real physical improvement, demonstrate a wider sweep. **Minutes 2–4** — spot a rabbit peeking out of a burrow, discover how the second puzzle differs, make a choice between tank space and reach. **Minutes 4–7** — bring back a cat or duck, optionally help another player spin a pinwheel. **Minutes 7–10** — finish the meadow, decorate or explore the opening valley. These are pacing hypotheses for B, never countdowns.

On return, load the player by the most recently completed habitat. Let a favorite greet them. Display a quiet summary of new coins and one unfinished album goal. No missed-day punishment, forced check-in, daily payment prompt or claim obstacle. A player can end a session after any delivery.

### One cooperative event worth recording

In B, when the windmill is active, a big downy goose drifts into the field stuck in a crown of leaves. Puff each of three leaf knots to untangle it. Each cleared knot reveals a duckling to sweep. Finish together to send the goose gliding through a flower arch. All qualifying contributors receive an identical cosmetic feather for first completion and a modest coin bonus on repeats. Track unique event and participant IDs. One player can complete all knots in sequence. The timer governs the breeze animation, not forfeiture. A missed event is replayable at the windmill. No requirement to invite or pay.

### Expansion after the meadow is liked

1. **Reedwater** adds rafts and currents that redirect airflow. One new catch behavior before any visual variants.
2. **Orchard Heights** adds hopping between tree crowns, moving baskets and vertical air lifts. No forced precision jumping on touch.
3. **Cloud Nursery** adds cooperative air bridges, original sky creatures and decorative home tubes. Design a solo alternative for every route.
4. Keep the first four families valuable through interactions, outfits and room uses. Avoid adding zeros to currency to disguise identical gameplay. Build a new environment only after the previous one is readable and performs well.

## 06 • Economy that can be checked by hand

Use integer Coins. All numbers here are starting balance values for playtesting. Give every newcomer full access to the four species through normal play. No premium currency. No random paid rewards. No selling a player’s favorite by accident.

| Species | Per delivered member | First family bonus | Completed family rate per minute |
|---|---:|---:|---:|
| Chick | 10 | 30 | 6 |
| Rabbit | 14 | 36 | 9 |
| Cat | 18 | 42 | 12 |
| Duck | 22 | 48 | 15 |

Pay on deposit only. Exactly three or more delivered members of a given species permanently complete that family once. Count family progress across trips and clamp the displayed count at three. Additional members earn their ordinary delivery value and appear in short visiting animations. They do not multiply permanent rates. Preserve first sightings and unique appearances in the album. Explain duplicates as visits to the home, not an overflowing inventory.

**Unit checks before polish**

- Starting from zero, delivering three chicks pays 30 + 30 = 60. Buying the 50-Coin bell mouth leaves 10 before any passive tick. A first trip of one and second trip of two pays 10 then 50. Replaying either deposit pays zero. A later full load of three chicks adds 30.
- One complete set of four families earns 3 × (10 + 14 + 18 + 22) + 30 + 36 + 42 + 48 = **348 Coins** before time or event rewards. All four together generate **42 Coins per minute**. The three first-tier purchases total 290, leaving 58 before other earnings. Gate the windmill by those four family completions, never by remaining money.
- On the server, settle time using the old rate before changing the rate. Accumulate whole coin-seconds and retain the remainder when dividing by 60. Use elapsed time, not frame count. Credit quietly to the wallet. Only pulse for a visible milestone or delivery. A test clock pinned to zero makes the arithmetic reproducible.
- A has session income only. In C, consider an offline grant at 25% of the established rate for up to 120 minutes. Four families away for an hour would grant 630. That is large next to 290, so ship offline earning disabled until longer-term spending and progression tests justify it. Clamp elapsed time, settle once per profile version and test repeated joins.

### Gear bench

The bench is a small mint awning beside the pipe, with a rack of physical nozzle shapes. Approach brings up a labeled interaction. Pressing it opens the bench. Walking by never interrupts a catch. Preview a tool on a turntable and show its effect on real cloth ribbons. A single deliberate purchase equips the improvement immediately and leaves the previous appearance available.

| Track | Start | First purchase | Later tests | What changes visibly |
|---|---|---|---|---|
| Mouth | 36° | Bell mouth · 60° · 50 | Fan · 76° · 350 | Wider rim and a broader sweep of grass |
| Tank | 3 | Tall tank · 5 · 100 | Twin tank · 8 · 480 | Taller window, extra pips, extra visible seat |
| Reach | 16 studs | Long hose · 22 · 140 | Flex hose · 30 · 620 | Telescoping rings and more distant ribbons |

A implements the Bell mouth with a single Gear card and no inactive tabs. B introduces Tank and Reach. Never silently raise prices or gate the next species behind random drops. Rotate visual skins independently from stats. Keep every unlocked stat improvement active.

**Shop screen contract**

1. Top row says Gear, current Coins and a large Close button. Desktop has a left list of up to three tracks and one right-hand preview. Compact screens use one selected card and a horizontal selector with short labels. Do not put a scroll region inside another scroll region.
2. Default to the next affordable useful item. Render text such as “Bell mouth”, “Sweep 36° → 60°”, “Catch a wider group”, “50 Coins” and “Buy & equip”. The tangible difference sits above the price. The old and new arcs share one scale, origin and target distance.
3. On selection, preview only. A single press of Buy & equip sends one request. Disable while pending. A successful reply switches to Equipped, shows the new balance and pulses the pack rim once. Closing immediately after a request must not lose the result. Optionally step onto the nearby demo marker. It should be possible to buy and resume play in under five seconds.
4. With 39 Coins show “11 more Coins” and “Show me a flock”. The second action closes the bench and routes to a normal group. No Robux prompt, no auto-conversion and no hidden negative balance. Unowned upgrades always show a complete cost. Owned items offer Equip where appropriate. Maxed stats say Max.
5. Handle stale price, duplicate input, insufficient balance, response timeout and disconnect. Reconcile from canonical state before retrying the same transaction. If a sale succeeds while a panel is closed, refresh HUD and don’t reopen the panel. If the receipt is unknown, say “Checking your gear…” and refresh before enabling another buy.
6. A’s demonstration has targets at approximately −27°, 0° and +27° from a mark 14 studs away. With 36°, even 2 studs of lateral tolerance must leave at least one outside when aiming straight. With 60° all three qualify. Prove this in a geometry test and from the same camera before and after. Let new owners try it immediately. Change angle only, so the difference is interpretable.

### Album, home and the optional cosmetic shop

The Album opens to four illustrated habitat cards. Each has a family count, a readable silhouette and one clue, for example “Look for two dancing dandelions”. Show newly discovered animals first. Allow sorting by species, habitat, discovery and favorite. Add text search once content needs it, with the label “Search animals”. A heart changes display preference. A separate lock protects an arrangement. Neither implies trade. No trading in A–C.

In D, start with three direct, permanent cosmetic choices. A porcelain daisy nozzle changes the bell silhouette while keeping its aiming width. A raincoat set changes the three chicks’ idle pose. A glasshouse kit changes the roof, awning and matching sign. Also offer an earned decorative set of equal visual care. Let players preview on their own pack or home, cancel and compare. Keep paid options in a clearly labeled **Styles** screen outside Gear. No checkout on spawn, no fictitious crossed-out prices, spinning prizes, paid chance, time pressure or paywalls for capacity recovery.

Do not activate real payments in the prototype. If separately authorized later, use official Roblox purchase prompts and current platform-provided localized prices for the actual player. A permanent pass must check actual ownership server-side. Never trust a client success event. On cancellation return to the unchanged preview. On unavailable price or ownership state, disable checkout and explain. Keep repeatable paid products out of this design. If scope ever changes, use server receipt processing with durable, idempotent grants before acknowledging. Never sell the same entitlement twice.

## 07 • Art direction that survives a phone screen

**Look at Reference/Meadow.png first.** Make a little wind-powered park that someone repairs by hand. Its three recurring shapes are a flared trumpet, an oval window and four curved pinwheel blades. Repeat these in tools, roof vents, gates, sign brackets and one UI motif. The cohesive materials and the way objects join each other matter more than decorative density.

| Role | Color | Use |
|---|---|---|
| Deep ink | #153747 | Main text, hose ribs, shadowed trim |
| Viridian | #08756F | Primary button surfaces with white text, dark tool body |
| Mint | #53E0C0 | Painted gear edges, airflow, pad light |
| Corn silk | #FFF4D8 | Workshop fascia, paper panels, light fences |
| Marigold | #FFB338 | Latches, action chips with ink text, pinwheel |
| Terracotta | #D8643B | Leaf clusters and the one point of attention |
| Sage | #87B85B | Base meadow, broken by warmer and cooler patches |
| Blue mist | #BFE8F2 | Atmospheric distance and water highlights |

**Scale and assembly.** Start with a roughly 2.2-stud tall pack, depth around 1 stud, attached so it clears the torso on varied R15 sizes. Test R6 if enabled. Build the case from a rounded rear shell, base bumper, top cap, two amber gasket rings, window, three recessed vent slots and a strap or mounting plate. Each part has a physical reason to be there. A ribbed hose bows between two attachments without passing through the avatar. The nozzle has an outer lip, inset dark throat, narrow indicator band and a contrasting grip. No faceted block in place of the entire machine. Check it from the front, side and normal camera.

**Creatures.** A chick has a pear-shaped body, smaller cheek volume, warm underside, two little wings, distinct wedge beak, visible orange feet and off-center feather tuft. Its face is readable at 40 pixels. Use restrained dark eyes with one white glint, real silhouette changes and slight asymmetric head tilts. Avoid identical spherical pets distinguished only by ear color. Make a turnaround at player height. A rabbit’s leading feature is its falling ears, a cat’s is a curled tail and a duck’s is its broad bill. Tank occupants are compact display proxies with their own breathing animation. They never intersect each other or obscure the reticle.

**Handmade environment.** Round off prominent edges with modeled trim or simple curved forms. Anchor structures with small shadow feet, paths with irregular clumps of three grasses and bridge posts with shaped caps. Vary board lengths subtly, not with random tilts everywhere. Use restrained grain on wood, a satin painted finish on plastic, slightly rough terracotta roof tiles and a matte underside under every awning. Keep wide resting areas of grass. Remove floating props, repetitive identical trees, grid seams, untrimmed blocks and pointless pipes. No fluorescent rainbow floor or featureless gray baseplate in a review capture.

**Lighting.** Start in warm late morning with clear sky, a cool soft fill beneath eaves and a sun direction that puts a narrow bright edge on the pack. Ground the feet and fences with readable contact shadows. Keep the hen lit within the roof shadow. Verify the yellow chick against bright grass, orange leaves and cream wood. Add subtle atmosphere only in the distance. Avoid blown white plastic, heavy bloom, cinematic blur over gameplay, harsh black undersides and orange color grading. Check low graphics without depending on shadows for legibility. Adjust exposure against real screenshots.

**Motion.** Separate anticipation, travel and settling. Lean the chick 8–12° into the breeze before launch, tuck its feet, fan its wings, then let the tuft catch up. Use at most 5–8% squash on landing with a 0.16 s settle. Animate the whole group at slightly different phases. Idle blinks and head turns use independent intervals. No bobbing in unison. Keep the player’s arm pose connected to the nozzle during movement. Focus on correct grip, clear silhouettes, steady feet and no camera clipping. Movement never waits for a reward animation.

### HUD and typography

- Use a Roblox-supported rounded sans family such as Fredoka One for the occasional short heading if available. Use a legible medium or bold sans for labels, numbers and prices. Pick typography once, then check 1, 7, 8, 0, commas and all symbols at 100% scale. Reserve room for changing digit widths. No tiny all-caps paragraphs or stacked outlined text.
- Elegant silhouettes come from consistent spacing. Start with 4, 8, 12, 16, 24 and 32 pixel spacing steps. Aim for 48-pixel or larger primary touch targets and comfortable gaps. Corners about 12–18 px on cards, smaller on tags. Use one low shadow or a modest bevel. Keep edges and padding coherent when resized.
- Show Coins at upper left inside safe bounds. Put three tank pips adjacent to the nozzle control and a text equivalent such as “2/3” in reach of the eye. Collapse the Album and Home shortcuts to an easy-to-reach strip. The center is for animals. Hide unavailable features in A. Aim for less than a fifth of the world obscured during normal collection.
- On a full tank, animate one brief ring, show “Tank full • Head home” plus a house and a route, then leave the player alone. Never flash a store icon. If a receipt gives +60, show one tidy label at the nest with an optional breakdown. Do not fire a label per coin or spawn confetti on each click.
- Button down takes around 65 ms to scale to 97%, release around 125 ms. Panels ease in over 170–210 ms, exit in 140 ms. Interrupt any pending tween cleanly. Reduced motion uses a short opacity change. Gamepad selection has a visible focus ring and a reliable return target. Verify safe insets, longer localized strings, low contrast situations, limited hearing and color blindness. A text label or distinct shape must carry every meaningful color state.

## 08 • The sound of the pack

If delivered with the kit, audition `Reference/Vacuum-Sound-Preview.wav` and consult `Audio/README.md`. It is a compressed timing sketch for two trips. Map the eleven original mono WAV files to event keys. Use authorized IDs only. If upload or moderation is pending, build an audio adapter with silent fallbacks, a mapping file and a local event log. Do not claim in-game sound was tested until every ID loads in the actual experience.

| Trigger | Cue in Audio | Behavior |
|---|---|---|
| Chick peeks out | Chick.wav | Tiny location cue. Throttle the whole flock to once per 6 seconds outside the tutorial. |
| Clear leaves | Puff.wav | Short outward breath. Reverse the visual direction instantly. |
| Sweep held | Purr.wav | One soft loop per local nozzle, 100 ms up and 160 ms down. Dip under arrival notes. |
| Confirmed arrivals | Catch-D5.wav, Catch-Fs5.wav, Catch-A5.wav | Ascend within a sweep. Hold the third note for larger groups and batch dense arrivals. |
| Tank reaches capacity | Full.wav | One gentle answer per transition. Delay if the last note would be masked. |
| Deposit | Tube.wav | Travel from pad to nest with distance falloff. Never pan sharply under headphones. |
| New family | Reunion.wav | Resolving D. Play once per newly completed family, even if a replication message repeats. |
| Deliberate UI selection | Button.wav | Soft and dry. Never on cursor travel. |
| Equip success | Upgrade.wav | Begin on authoritative success only. |

Leave room for silence. Keep the motor below catch cues. Cap other players' prominent motors at the nearest two and reduce them strongly, or replace them with one low nearby rustle. Restart no loop on ordinary target changes. Test ten rapid input changes, reset mid-sweep, leave the shop and visit six busy plots. Look for stuck or stacking sounds. Check 30 seconds of repeated motor playback after Roblox encoding. Provide Music, Effects and Creatures sliders, mute and reduced-intensity options.

Later, commission or compose a daylight bed at about 92 BPM in D major. Try muted plucked strings, a brushed shaker, an occasional airy wooden flute and distant wind. Write a sparse 16-bar phrase, leave eight bars of space, then vary the answer. Keep high bells out of the catch register. Use a quieter layer at home and a gentle rhythmic layer in the field. Crossfade over two bars. Music should feel calm after twenty minutes. A ships without an unlicensed placeholder track. Core play must make sense muted.

## 09 • Technical contract

Write clear, typed Luau. Favor small modules with obvious ownership. Adapt names to verified existing structure. Keep client visuals separate from game state. Avoid a framework migration for a four-animal prototype.

| Location | Responsibilities |
|---|---|
| ReplicatedStorage / VacuumShared | Read-only tuning, species catalog, state types, input intents, remote definitions, formatting and pure cone math |
| ServerScriptService / VacuumServer | Boot, plots, encounter spawns, sweep checks, cargo, delivery ledger, wallet, gear, profiles and event metrics |
| ServerStorage / VacuumTemplates | Clean home prefab, encounter templates and server-only authoring assets |
| StarterPlayerScripts / VacuumClient | Input, soft targeting, camera offsets, local creature presentation, air effects, sound, HUD and screen transitions |
| ReplicatedStorage / VacuumAssets | Lightweight proxy meshes, effect templates, approved asset mappings |
| Workspace / VacuumWorld | Authored region, paths, plot anchors, pad volumes, shelter markers, blockers and presentation anchors |

Use stable numeric IDs scoped to one session for field creatures, never their appearance as identity. Implement a single lifecycle per encounter. Hidden → revealed → being pulled → committed to cargo → delivered → recycled with a new ID. Return incomplete pulls to revealed on interruption. Keep committed inventory independent of the character. Each arrival animation is a view of a committed state change. A visual object is never currency.

### Networking and correctness

- Client sends intent with an input sequence and finite, normalized aim. The server supplies tool origin, ownership, gear values, eligible targets, range, angle, visibility, cooldowns, capacity and rewards. Use the character’s current plausible pose and reject implausible or blocked interactions. No client-provided cash, final animals, prices, timestamps for income or player identity.
- Predict air, reticle and lean locally. Start with a 10 Hz server sampling loop for active players, a bounded rate of aim updates and a short input timeout. Interpolate cosmetic movement per frame only where needed. Send compact changed state with monotonic revisions, ignore stale updates and support a fresh snapshot. Validate type, size, membership, distance and request rate. Keep handlers cheap for invalid data.
- Choose by visibility, progress, angle, distance then stable ID. For personal clusters filter by owner. For a shared single target, resolve contention once on the server without yielding between checking eligibility and reserving capacity. The other player retains all progress on their own targets and gets an immediate alternative. A cooperative event uses participant credit by design.
- Treat home delivery as one mutation. Validate owner and position. Snapshot unique cargo IDs. Settle elapsed income, compute the deltas and family transitions, clear only accepted cargo, increment state revision, record the batch and send one result. Ignore entry repeats for empty or already-settled cargo. No payment from an animation callback. If a cosmetic pipe fails, retain the payment and refresh the view.
- Gear requests include catalog key, expected tier or revision and request ID. Resolve cost server-side. Serialize wallet changes per player. Double tapping with the same ID returns the original result. A different ID aimed at the already-owned tier also cannot spend twice. Bound transient request history. Prevent a delayed stale response from overwriting newer state.
- During A and B use in-memory profiles and document that closing the session resets them. Keep cargo on character reset in the same session. End sessions cleanly. Clear timers, loops, input connections, highlights, temporary models, pad contacts, plot assignment and reservations when appropriate. If a player rejoins, never show them the prior owner’s family.

### Saving and content safety for C

Use a separate, explicitly authorized test experience for real data tests. Do not turn on production Studio access. Use one versioned server profile containing wallet, rate remainder, species delivery totals, discovered appearances, favorites, arrangement, upgrade tiers, confirmed cargo, tutorial milestones, last settlement, schema version and revision. Derive rates from permanent family flags. Never serialize Instances. Document defaults and migrations.

Implement tested session ownership, atomic updates, bounded retry with backoff and jitter, staggered autosaves, leave and shutdown handling and conflict detection. No side effects in an update transform that can be retried. If loading fails, keep the profile read-only or present a clear retry. Never overwrite an established profile with defaults. Test a simulated crash after deposit but before client acknowledgement, stale session reconnect, two servers contending, repeated grants, invalid old data and failure while saving. Explain the actual recovery window. Purchases remain disabled until durability is proven.

### Performance guardrails

Aim for responsive 60 fps on desktop and at least a steady 30 fps on a chosen lower-end test phone with six occupied plots. These are targets. A device emulator checks layout, not hardware throughput. Record actual device, graphics level, client count, scenario, frame time distribution and any unmeasured dimensions.

Start with one scheduler for active groups, anchored non-colliding decorative proxies, cached source positions, visibility culling, pooled flight effects and a cap on near-detail animals. Keep expensive ray tests for plausible candidates only. Avoid a server loop or replicated position tween for every decorative chick. Disable unnecessary touches, queries, shadows and particles. Replace distant families with sparse idle proxies. Profile before and after changes. After 20 catch/deposit cycles and three respawns, compare active connections, instance counts, audio voices and memory trend with a warmed-up baseline.

## 10 • Milestones and evidence

**A — Build now.** One polished meadow, six home positions using one reusable design, chick family with three personal starters per player, normal repeatable chick groups, Puff, Sweep, three-seat transparent tank, working pad and pipe, one nest reunion, one server wallet, one earnable Bell mouth with comparison test and a minimal usable HUD. First-run assist, settings and audio hooks must work. If sound IDs are missing, verify event timing using logs. Include a route back home and a second trip that feels different. No real store, saving, extra zones, social systems or elaborate menus.

**B — Once A is enjoyable.** Add the rabbit, cat and duck in that order, each with its puzzle, home behavior, earnings and distinct cues. Build the full Album, three gear tracks, home decorations and one co-op goose event. Finish the windmill reveal. Demonstrate all four families solo and together. Keep the initial route short.

**C — Prove stability.** Implement tested persistent profiles, safe migration, low-graphics art pass, hardware tests, real approved audio, localized strings, analytics in a private published test environment and recovery. Resolve data loss, duplication, network and accessibility issues before advertising.

**D — Soft launch.** Review whether new players understand the promise and choose to replay. Use honest screenshots, optional cosmetic previews and opt-in public updates. Release only after the owner authorizes publication and any real payment integration. One small meaningful addition at a time. If groups enjoy decorating more than chasing rarity, invest in animal behavior and home props first.

### Required A playtests

| Test | Pass condition |
|---|---|
| Clean join | Spawn with readable target and usable controls. No modal ad or forced camera. Three starter IDs are available to each player. |
| Partial delivery | Deliver 1 then 2. At a frozen clock the total is 60, one family, one nest. Enter empty and gain nothing. |
| Full delivery | Deliver 3 in one sweep. Three visible arrivals, one clear full cue and a single payment. Replay the batch without changing balance. |
| Near miss | A target behind a wall, outside reach or behind the player stays in the world. No fourth catch with three occupied seats. |
| Interruption | Release early, turn away, open Gear, reset or lose focus. No stuck motor, camera offset, ghost pull or missing committed cargo. |
| Purchase | At 49 Coins purchase fails. At 60 it leaves 10. Repeated requests, stale requests and repeated UI taps do not spend more. |
| Physical improvement | At the same mark and aim the old nozzle misses the outside targets, new one acquires all three. Do not change distance or silently expand aim assist. |
| Two clients | A visitor cannot deposit at another pad. Both can finish the tutorial. One shared claim pays once if shared targets exist. Disconnect during a pull and free the slot. |
| Six clients | Six unique pads and paths. No shared UI or income. No stuck audio at a busy home. Plot recycling clears former residents. |
| Mobile | Walk, aim and release with two thumbs. Test small landscape phone and tablet, real screen insets, menu open and close, long prices and default jump. |
| Readability | A muted playthrough still explains Puff, full, Home, Gear and equipped. Reduced motion avoids camera movement. Another tester can describe the change. |
| Endurance | Twenty full loops and three resets. No repeated errors, duplicated home models, stranded encounters or accumulating voices. |

Use only supported tool capabilities. If MCP cannot run multiple clients or a physical phone test, complete the available solo checks and supply an exact manual test sequence for the rest. Mark those **unverified**. Do not label a simulation of two profiles a real multiplayer pass.

### Review protocol

Capture a wide spawn frame, first puff, mid-chain, chick behind the tank window, deposit in motion, reunion, shop preview, post-purchase aim and small-phone HUD. Take a short clip of the chain and deposit if supported. Compare each shot to the reference at normal size and around 320 pixels wide. Check nozzle direction, tank clarity, silhouette, empty space around the path, readable face, color separation, shadow, typography and button collision. Make one focused correction pass for each failure and repeat until stable or a specific dependency blocks it.

Record code versions, visual captures, observed test cases, errors, substitutions, untested items and pending asset approvals in a short local report. Save the verified Studio version with a meaningful version note if available. Confirm that no public release occurred. Return the changed files and Studio paths, the best three captures, controls to try, measured results, incomplete items and the single feature you would tune next.

## 11 • Learn whether this deserves a larger build

Recruit a small varied group for a first usability round, ideally ten permissioned testers including touch users. Don’t coach them during the first minute. Ask “What did you think the leaves would do?”, “Where do the animals go?”, “What changed when you bought that?” and “What would you show somebody?” Record observations without chat content or personal details. Ten sessions can reveal confusion. They cannot predict launch success.

**Proposed gates for this first round** — eight of ten complete a first deposit unaided within 45 seconds, seven identify the improvement without a hint and six attempt another group voluntarily. Record assisted completions separately. A single serious currency, account or progression bug blocks expansion regardless of those counts.

**Instrumentation.** In Studio, log locally with a test session ID. Later use server-side events in an authorized published test experience. Use one onboarding funnel per new player for ready, revealed, first catch, first deposit, first purchase and first post-upgrade catch. Record full tank, assist, interrupted input, second deposit, purchase rejection and reunion as separate events. A partial deposit can precede a full tank, so never require full tank as a funnel step. Deduplicate events and keep dimensions bounded. Distinguish first-timers, returning users, device class and release. Track medians and slower tails.

| Observation | First experiment |
|---|---|
| Clicks but early exits | Make the opening camera match the thumbnail’s actual action. Measure time to movement. |
| Players sweep the leaves forever | Test contextual auto-puff against separate Puff. Keep the active puff for later puzzles. |
| Full tanks with no deposits | Move the pipe entrance into the catch sight line. Retest on phones without audio. |
| Purchases but no second sweep | Move demonstrator chicks into view on shop close and make the new rim unmistakable. |
| Frequent repeat trips but little attachment | Let one named favorite greet the player on return and inspect home interaction rates. |
| Long first sessions, weak returns | Ask what felt finished. Test an unfinished visible habitat clue before introducing new currencies. |

**Packaging for discovery.** Keep Vacuum Up Animals as the working project name. Before release compare it with a more distinctive title such as “Breeze Pack • Animal Rescue”, subject to a fresh name check. Produce three truthful 16:9 screenshots from the actual build. A shows three chicks in one curved current, B a chick looking out of a nearly full tank, C the tube landing beside the hen. Keep one visually dominant action per frame. Try one change at a time and compare qualified starts, bounce, second-trip completion, repeat play days and intentional friend play for comparable traffic. Treat a bigger event peak as different from sustained ordinary-day activity.

**First short clip.** Open on the three airborne chicks. Cut backward to the wiggling leaf pile. Show one puff, the three-note sweep, the transparent turn in the tube and the chick landing on the hen’s head. End by showing the wider nozzle catching a spread the original missed. Use the actual mix. Don’t claim an unbuilt feature, fake an animal’s rarity or show a cinematic that the player could never experience.

**Definition of success for this run.** A new player can make a funny thing happen, follow it all the way home, buy a visibly different tool and want to try it again. Build that small experience exceptionally well before scaling it.

