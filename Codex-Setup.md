# Vacuum Up Animals • Apps, plugins and setup

**Windows · Local Codex with Roblox Studio already connected · 19 December 2026**

The highest-value addition for this project is a feedback loop. Give Codex a reference, let it make a small change, have it play the result, and ask it to compare captures against the reference. Install a new tool only when it adds something to that loop.

## 1. What to use first

| Priority | Tool | What it gives this project | Connection |
|---|---|---|---|
| Keep | [Roblox Studio MCP](https://create.roblox.com/docs/studio/mcp) | Inspect the actual place, change Luau and objects, run a playtest, inspect frames and output | Already reported connected in local Codex |
| Add now | [AGENTS.md](https://developers.openai.com/codex/guides/agents-md) and [a project skill](https://developers.openai.com/codex/skills) | Durable instructions and a repeatable inspection called vacuum-check | Both files included in the kit |
| Add now | [Studio Version History](https://create.roblox.com/docs/projects/version-history) | Recover a place version if an art or code pass goes wrong | Built into Studio |
| Add for scripts | [Script Sync](https://create.roblox.com/docs/scripting/sync) and [GitHub Desktop](https://desktop.github.com/) | Review line-by-line script changes and roll them back | Local files and Git. A remote is optional |
| Add for layout precision | [Figma](https://developers.figma.com/docs/figma-mcp-server/remote-server-installation/) | Named UI frames, measurements, colors and screenshots | Optional official plugin or remote MCP |
| Add for custom 3D | [Blender](https://create.roblox.com/docs/art/blender) and [Studio Importer](https://create.roblox.com/docs/studio/importer) | Rounded nozzles, shell seams, animal silhouettes and custom rigs | Export/import files |
| Use for sound | [Audacity](https://www.audacityteam.org/download/) and [Creator Hub audio](https://create.roblox.com/docs/audio/assets) | Edit the included WAVs and supply approved Roblox IDs | File handoff followed by platform upload |
| Use every build | [Studio testing modes](https://create.roblox.com/docs/studio/testing-modes), [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler) and a phone | Check controls, six plots, frame drops and real-world legibility | Built-in tools and manual device testing |

Your existing local Codex session already reached the place. Keep that working sign-in. The workflow below requires no additional OpenAI API integration. Your Pro plan does not grant permission to a Figma file, upload a Roblox asset, pay for a third-party plugin or sign in to GitHub. Use the strongest reasoning option you have available for architecture, multiplayer faults and cross-file review. Use a quicker option for short label changes. Let one session write to the active place. Other reviewers can inspect snapshots or branches.

## 2. Start the project in five minutes

1. In Windows Explorer, right-click the ZIP and use **Extract All** to a new temporary folder. Open the extracted folder. Copy its contents into the existing local **VacuumUpAnimals** project folder. Preserve `.agents`, `Reference`, `Audio` and `Research`. Keep the instructions at the project root. If the project already contains AGENTS.md, merge the project-specific rules after reviewing them. Preserve unrelated work. Never extract on top of another game.
2. Open **Vacuum Up Animals** in Studio and leave it in Edit mode. In your local Codex app open the same project folder and start a fresh conversation so the project instructions load. In a CLI session use `/mcp` to inspect active servers. In Windows PowerShell, if Codex CLI is installed, `codex mcp list` shows configured servers. A configured name is only the first check.
3. Paste the **first run** message below. You do not need to paste the entire master brief when Codex can see the files. It will use the live Studio ID. The previous connection identifier can change.
4. Keep the first run scoped to the opening playable loop. Have Codex show the actual captures, especially a wide phone frame. Do not mistake concept art or a generated model for a tested play session.
5. After the first pass, use the review message. If the skill menu doesn't show vacuum-check, ask Codex to read `.agents/skills/vacuum-check/SKILL.md` directly. A project skill can need a new session to be recognized. Avoid moving these instructions to a global Codex folder where they might affect Delivery Chaos.

### First run

~~~text
Read AGENTS.md, Vacuum-Master-Prompt.md and Research/Findings.md. Inspect Reference/Meadow.png and Audio/README.md. Use the Roblox Studio MCP connection to match place 100927498950635 and universe 10791073550. Recheck the current Studio ID and inspect live state before editing. Build Milestone A only. Work through gameplay, visual polish, tests and corrections. Keep public publishing, live purchases and production data off. Finish with the vacuum-check review, actual captures, test outcomes and any missing asset permissions.
~~~

### Review an existing build

~~~text
Use $vacuum-check for a read-only review of Vacuum Up Animals. Play through a puff, a three-chick chain, a partial delivery, a full delivery and the first upgrade. Compare the opening and the upgrade demonstration with Reference/Meadow.png and the master prompt. Rank the three most visible mismatches, give evidence and suggest a small fix for each. Do not publish or modify the saved place.
~~~

### Fix only what is wrong

~~~text
Correct the three reviewed issues in the existing build. Preserve every unrelated object, color, script and working behavior. Capture the exact same camera positions before and after. Check desktop, phone layout and the console. Explain how to reproduce the improvement. Do not claim reduced frame time unless you measured it under the same conditions.
~~~

### If Studio stops appearing

In Studio open **Assistant → … → Manage MCP Servers → Enable Studio as MCP server → Quick connect → Codex CLI**. Restart the local client after a configuration change. Check for the green client indicator and call `list_roblox_studios`. Confirm both numeric IDs. If two windows show the same place, use the intended current instance only. Do not reinstall a working bridge. See [Studio connection and tools](https://create.roblox.com/docs/studio/mcp) and [Codex MCP](https://developers.openai.com/codex/mcp/).

## 3. Get precise results from Studio MCP

Ask Codex to inventory the tools exposed by your version first. Some generation features may be unavailable, limited or require separate approval.

| Task | Capabilities to look for | What to ask Codex to prove |
|---|---|---|
| Find the project | list_roblox_studios, search_game_tree, inspect_instance | The place and universe match, the script has one owner and prior work is preserved |
| Check code | Script read/edit tools, execute_luau, get_console_output | Edit, server and client contexts were chosen deliberately and errors have been inspected |
| Check the feel | start_stop_play, user_keyboard_input, user_mouse_input, screen_capture | A real press, hold, release, flight, deposit and new balance. Record motion for timing bugs |
| Prototype a shape | store_image and generate_procedural_model where available | Reference is available on the local machine. Try a nozzle alone, then evaluate grip, scale and part count |
| Explore a surface | generate_mesh or generate_material where available | One replaceable prototype, correct pivot and collision, legible silhouette on low settings |
| Animate | generate_animation if suitable for the player rig, Studio Animation Editor for animals | A hand gripping a nozzle and actual custom animal joints. R15 animation generation does not rig arbitrary chicks |
| Checkpoint | save_place and Version History | A named saved version with the correct target and no public publish |

**A useful standing request** — “Do not tell me the game looks polished because instances exist. Show me one picture at player height, one phone frame and the movement between them. If something looks flat, correct one cause at a time and show the same view again.”

## 4. Source control with low setup risk

**Recommended today** — Studio owns the place. Git tracks the scripts, instructions and source art you deliberately place on disk. Keep a Studio version before a big pass. Version History and a local Git commit cover different things.

1. Start a local Git repository in the project directory if one doesn't already exist. Use GitHub Desktop or Git. Avoid making a second nested repository. Keep untracked personal material and secrets outside it. Publishing to GitHub is optional.
2. Once the project folders exist, prepare three empty disk directories. Use Studio Explorer to right-click each matching code-only folder and select **Script Sync → Sync with Directory…**.

| Studio folder | Disk directory |
|---|---|
| ServerScriptService / VacuumServer | src/server |
| ReplicatedStorage / VacuumShared | src/shared |
| StarterPlayer / StarterPlayerScripts / VacuumClient | src/client |

3. Check the conflict preview. If Studio has the working code and the disk folder is empty, preserve the Studio version. Inspect every deletion. Script Sync is bidirectional, including supported deletions. Keep models, remotes, tags and attributes out of the synced script structure. Place world objects remain in Studio.
4. Make a small comment edit in a test script. Verify it reaches the opposite side once, restore it, and review the local diff. Tell Codex which paths are synced. Use disk edits for synced code and MCP for world authoring and playtests. Never paste the same script twice.
5. Commit a baseline, then small changes such as “Add authoritative chick catch” or “Align landing trigger with ring”. Pair each milestone with a saved place version. Before reverting or switching branches, stop play, pause relevant sync or disconnect the mapping, inspect both sides and reconcile deliberately.
6. If you later want remote reviews, sign into GitHub and connect its official plugin to only the chosen repository. Verify with a read-only request to summarize one commit and list changed files. Local Git works without this integration. Never paste a token, cookie or account password into a prompt.

**Later, only if needed.** [Roblox’s workflow comparison](https://create.roblox.com/docs/projects/file-based-workflows) explains Rojo, Luau LSP, StyLua, Selene and Rokit. Use [Rojo](https://rojo.space/) for a deliberate move to a file-managed project. Migrate on a copy. Never run Rojo and Script Sync as competing writers to one tree. Luau LSP improves editor feedback, StyLua formats code, Selene catches suspicious patterns and Rokit can pin team tool versions. Start with Studio’s existing analysis. Additional toolchains cost maintenance.

## 5. Figma, UI and visual feedback

Figma is the optional connection most likely to help if Codex keeps missing your menu layout. You can get nearly the same feedback from a marked-up PNG and a named comparison frame.

- **Option A.** Use the official Figma plugin if available in the local Codex client. Sign in and allow only the relevant file or project. Verify by asking for the design context and screenshot of a specific named frame.
- **Option B.** With Codex CLI on Windows, first run `codex mcp list`. If Figma is absent and you prefer a direct connection over the plugin, use the [official Figma instructions](https://developers.figma.com/docs/figma-mcp-server/remote-server-installation/).

~~~powershell
codex mcp add figma --url https://mcp.figma.com/mcp
~~~

Sign in when prompted. For a configured server still requiring authentication, use `codex mcp login figma`. Restart the local session and verify access before relying on a link. Choose one method. Figma account permissions and limits apply.

**Make four frames.** Use a landscape phone at 844 × 390, a second narrow phone at 667 × 375, a tablet at 1024 × 768 and a desktop at 1440 × 900. Label layers by function. Include Gear at 49 Coins, Gear at 60 Coins, Pending, Equipped and a long localized label. Share the specific frame link. Codex should translate spacing and components to Roblox UI, not insert the whole menu as an image.

In Studio open the [Style Editor](https://create.roblox.com/docs/ui/styling/editor) and use Create Design when starting a new style set. Reuse existing styles if present. Store palette and spacing centrally. Use actual Roblox buttons, focus order and scalable text constraints. Compare the result in the device emulator at the same viewport. State precisely what changed, such as “Keep the title anchored. Increase the purchase row by 8 pixels and remove the second outline.”

## 6. Art, animation and sound

**Start with original geometry.** Use Studio for blockout, Blender for the hero pack and four animal silhouettes. [Roblox’s Blender guide](https://create.roblox.com/docs/art/blender) and the [Importer](https://create.roblox.com/docs/studio/importer) cover the asset path. Keep editable source and a game export in separate folders. Import one chick at a time. Check its pivot under the feet, forward axis, normals, rig, materials, collision and scale beside an avatar. Inspect the silhouette again at 40 pixels. Use the [Animation Editor](https://create.roblox.com/docs/animation/editor) for a blink, hover, landing and a signature home gag. Avoid a second local bridge with broad code execution just to import a mesh.

| Optional Studio plugin | Specific reason to install | When to skip |
|---|---|---|
| [Archimedes by Scriptos](https://create.roblox.com/store/asset/144938633) | Rough out rounded fence runs or a pipe path | A single authored curve or a Blender pipe already works |
| [Brushtool by XAXA](https://create.roblox.com/store/asset/2268520847) | Paint sparse, irregular grass and pebble groups outside paths | The scene already has a lot of instances or foliage covers targets |
| [Moon Animator 2 by xsixx](https://create.roblox.com/store/asset/4725618216) | Optional paid tool for multi-rig sequences or a trailer after the core is proven | The built-in editor handles the first chick and gear animations |

These are Studio-side tools. Installing one does not give Codex a new MCP command. Check the creator identity, latest permissions, reviews, compatibility and current price. Test one plugin at a time in a private copy. Inspect imported contents for scripts. See [Roblox’s third-party asset guidance](https://create.roblox.com/docs/scripting/security/third-party-vulnerabilities).

**Audio handoff**

1. Listen to the stereo preview in Reference. Audition the individual mono WAVs from Audio. Use Audacity to change the motor or soften the third catch if needed. Preserve originals. The included synthesis source is optional and does not run in Roblox.
2. In Creator Hub or Studio Asset Manager, import the eleven individual WAVs under the intended owner. Verify the account has sufficient upload capacity and each file is approved. Leave the combined preview out of the game. If moving to a group later, check asset rights and target experience permissions again.
3. Give the experience permission to play each private asset. Record the cue name, owner, approved ID, duration, intended trigger and status in the included Audio asset register. Have Codex map only verified IDs to the adapter. Never substitute a random marketplace sound because an upload is pending.
4. In a private playtest, verify a full sequence, mute, focus loss and 30 seconds of motor looping. Check for access errors and seams after encoding. Compare headphones with actual phone speakers. [Audio asset requirements](https://create.roblox.com/docs/audio/assets).

## 7. Testing, analytics and when to expand

- Use the Studio playtest dropdown **Server & Clients**. Start with two, then simulate six if the computer can handle it. Walk player A onto player B’s pad, reconnect one client and verify income and occupancy. Test solo on a real lower-end phone as well. Never label desktop emulation a phone performance test.
- Use [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler) during a busy catch, deposit and respawn. Record client count and hardware. Review [test on hardware](https://create.roblox.com/docs/performance-optimization/test-on-hardware).
- Keep Studio saves mocked until a distinct test experience exists. [Data stores](https://create.roblox.com/docs/cloud-services/data-stores) can expose live data if Studio is granted access. A second place in the same universe shares the data. Use a separate test universe for persistence.
- Start with a local event trace and the included observation form. [Roblox funnel events](https://create.roblox.com/docs/production/analytics/funnel-events) are sent server-side in published games. Do not publish just to test a log. Compare first deposits, assistance, purchases, second trips and return behavior with [Home discovery signals](https://create.roblox.com/docs/discovery).
- For approved marketing later, use accurate [thumbnails](https://create.roblox.com/docs/production/publishing/thumbnails). Check the [monetization guidance](https://create.roblox.com/docs/production/monetization), [regional pricing](https://create.roblox.com/docs/production/monetization/regional-pricing) and [pass documentation](https://create.roblox.com/docs/production/monetization/passes) before introducing cosmetics. No live payments are required for the prototype.

**What to skip for now.** A second Roblox bridge, an external database, a separate paid AI coding subscription, an auto-publisher, unreviewed plugins that demand extensive permissions and a dozen art generators. A useful connection should give the local agent a specific missing input, an action it could not already take, or evidence that a change actually worked.

