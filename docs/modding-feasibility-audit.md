# Modding feasibility audit (issue #2)

Status on 2026-12-31: **in progress. No GO decision yet.** Placing objects, adding a named shopkeeper and trading work
in the installed game. Protection, quests, moving residents and performance have not been tested.

## Installed environment (REQ-A01)

| Item | Finding |
| --- | --- |
| Game | Palworld v1.1.1.106792, Steam build 27405241, x86-64; Unreal Engine 5.1 according to the community docs |
| Existing mods | None before this audit |
| Hardware | RTX 4070 laptop, 8 GB VRAM, driver 610.91 |

| Tool | Version | Licence | Compatibility evidence |
| --- | --- | --- | --- |
| [UE4SS, Palworld build](https://github.com/Okaetsu/RE-UE4SS/releases/tag/palworld-4.0.0) | 4.0.0 | MIT | Loaded on v1.1.1 |
| [PalSchema](https://github.com/Okaetsu/PalSchema/releases/tag/0.6.73) | 0.6.73 | MIT | Release notes say updated for 1.1; loaded on v1.1.1 |
| [Palworld Modding Kit](https://github.com/localcc/PalworldModdingKit) | commit 4e3406b | None stated | Used only to look up class and function names |

Alternatives: Steam Workshop packages (Pocketpair's own loader), LogicMods (Unreal 5.1 blueprints) and Pak asset mods.
The Workshop showed a notice on 2026-12-31 that uploads were temporarily suspended.

## Documentation found

- [Pocketpair's mod docs](https://github.com/pocketpairjp/PalworldModUploader/tree/main/PalworldModUploader/docs/en) cover packaging,
  installing and uploading. They say they do not explain how to create a mod and point to the two community sites below.
- [PalSchema docs](https://okaetsu.github.io/PalSchema/): tables, buildings and spawns. Its `npcs` shop support is only visible in the source code.
- [Palworld Modding Docs](https://pwmodding.wiki/) and the [PalMods course](https://www.palmods.gg/docs/authors/creating-mods):
  setup, Lua, packaging and testing.
- No guide was found for original quests, NPC movement or keeping hostiles out of an area.
- Pocketpair's [mod guidelines](https://guideline.palworldgame.com/palworld-mod-guideline) could not be read (the page came back empty).
  **Read them before publishing anything.**

## What existing mods show

Read on 2026-12-31. Source code was read but not run, and none was copied. "Page" means only the author's description was read.

| Mod | Read | What it shows for us |
| --- | --- | --- |
| [Palworld Quests](https://steamcommunity.com/sharedfiles/filedetails/?id=3797057330) 0.2.2 | Source | Own quest system in Lua: objectives, rewards, story chains, and progress in a file. Existing game characters act as quest givers |
| [Palworld AI](https://www.nexusmods.com/palworld/mods/6391) 6.59 | Source, not its Python bridge in full | Human NPCs walk to a target with `MoveToActor`, can be made to stand down, and can be spawned and hidden. Chat replies come from a local AI model |
| [PalworldVO](https://steamcommunity.com/sharedfiles/filedetails/?id=3773116923) | Page | The talk window can be hooked from Lua |
| [Passive Pals](https://github.com/Alkeari/PassivePals-PUBLIC) | Source | Wild Pals' reactions can be changed per creature through `AIResponsePreset` on the AI sensor |
| [Pal Event Director](https://github.com/throndir2/PalEventDirector) | Source | Spawns human NPCs with `SpawnNPCForServer` and directs them; its author reports crashes and calls it a laboratory build |
| [Admin Commands](https://github.com/dkoz/AdminCommands) | Source | Spawning any NPC at given coordinates |
| [Archipelago](https://github.com/willekeh/Palworld-Archipelago) (MIT) | Source | `PalQuestManager:OnCompletedQuest_ServerInternal` can be hooked |

Published type listings also show, untested by us:
- The game's own NPC spawner, `BP_MonoNPCSpawner_C`, has a walking route (`PathWalkArray`, `WalkPointRefarence`).
- The game's NPC conversations have functions to check for, take and give items (`HasRequestItem`, `CunsumeRequestItem`, `AddItemToInventory`).

Lessons from those two mods' code, comments and changelog, untested by us:
- **Talking:** hook `PalPlayerController:RequestStartNPCTalkFlow` and `PalNPCTalkFlowComponent:RequestStartTalkFlow`;
  `GetTalker` returns the character.
- **Talkable residents:** the author found a spawned human had no Talk prompt without a unique NPC ID and a squad, never
  finished this, and switched it off. Our shopkeeper uses the game's own spawner, so check his Talk prompt first.
- **Own dialogue:** Palworld Quests does not add text to the game's conversation window. Treat that as unsolved.
- **Walking:** turn the NPC's own AI off with `SetActiveAI(false)`, then give it a destination. Both mods act on characters near the player.
- **Standing down:** `GetHateSystem():ChangeHate` lowers a character's anger at a target. This may stop a pursuit (A05).
- **Rewards:** adding items directly works in single player; multiplayer needs the server to do it.
- **Progress:** a separate file per player. Ours must also be kept per world.
- **Crash causes reported:** scanning objects on the title screen or while loading, hooks that trigger themselves, starting
  timers twice, and hooking the item-added function.

Palworld AI lists no licence in its download, and neither does Palworld Quests. Passive Pals' licence forbids modified or derived versions, and several other mods state no licence.
We may use facts about the game's own functions, but must write our own code.

## Requirement results

Outcomes: demonstrated / partial / unsupported / not tested. Evidence: [session results](evidence/modding-feasibility/session-results.md).

| ID | Outcome | Result | Missing, and next smallest step |
| --- | --- | --- | --- |
| A01 | partial | Environment, tools and comparable mods recorded above | None for single-player; recheck versions after a game update |
| A02 | partial | Our mod loads and logs a unique marker; uninstall removes every added file | Start the game once after removal |
| A03 | partial | Wall at a chosen point, no base needed, has collision, exactly one after leaving and returning, nothing left over in the save after a restart | The mod's own wall across a restart, and navigation around it, are untested; uses an engine cube, not an original mesh |
| A04 | partial | Named shopkeeper appears at a fixed point, exactly one after leaving and returning | Check his Talk prompt, walk him between two points with his AI paused, and check identity after a restart |
| A05 | not tested | `SetSpawnDisableFlag` exists, and Passive Pals changes how creatures react | Disable spawners in a zone, make creatures near it ignore people, then test pursuit by a wild Pal and a bandit, lowering their anger at the boundary |
| A06 | partial | Bought 3 wood for exactly 30 gold; purchases without enough gold took nothing | Use the real shop screen; check inventory and the packaged shop fix after a restart |
| A07 | not tested | `DT_PalQuestData` holds 156 quests as table rows, each pointing to a blueprint class. Palworld Quests runs its own quest system instead | Build one small quest in our own Lua: talk, bring items, get a reward once, save progress |
| A08 | not tested | Runtime placement of a mesh works | Package one original modular mesh with collision and LODs |
| A09 | not tested | None | Measure the same route with and without the mod |
| A10 | partial | Interim verdict below | Needs A05, A07 and A09 |

## Interim verdict

- **Demonstrated:** loading and removing a mod, placing objects, a named shopkeeper, custom stock and correct trades.
- **Credible but untested:** walking residents, stopping spawns inside the village, original quests, original buildings.
- **Unsupported:** nothing has been shown to be impossible.
- **Recommendation:** continue with small experiments. Do not start full village production.

## Recommended architecture so far

- PalSchema JSON for residents, shop stock and spawn points.
- A small UE4SS Lua script for what the tables cannot do: placed objects and linking the shop.
- Placed objects are recreated from mod files and never written to the save, so removing the mod removes them.
- Later, package it in Pocketpair's `Info.json` format instead of the manual test install.

## Risks

- Game updates can break UE4SS and PalSchema until they are updated. PalSchema needed new signatures for 1.1.
- PalSchema's `Shop` block does not attach the shop to the NPC, so the mod relies on calling the internal `SetupShopData`.
- What happens to a save containing our NPC data after the mod is removed is untested.

## Next steps

1. Protection (A05), because the village depends on it.
2. The outstanding checks for A02, A03, A04 and A06, in the same session.
3. One original quest (A07), then walking residents.
4. Benchmark (A09) before adding more content. Estimates follow once A05 and A07 have results.
