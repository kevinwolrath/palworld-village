# WedgeVillage — design brief

## Goal
A small, established NPC settlement that feels like part of Palworld's world, not a player-built base. The working name is WedgeVillage; the design is original and does not reproduce a town from another game.

## Visual direction
Late-medieval to early-Victorian rural market town: stone plinths, brick and timber walls, pitched slate roofs, shopfronts, chimneys, muted earth tones and restrained metalwork. Keep the silhouettes readable in Palworld's art direction. Begin with a modular kit and shared materials; confirm which usable game assets exist before relying on them.

## Initial layout
A main lane enters a market square, with a workshop, general store, inn, residential cottages and a small paddock around it. Footpaths connect each destination. Start outdoors with selective accessible interiors later. No exact world coordinates have been selected.

## Inhabitants
A merchant, smith, innkeeper, farmer and town resident provide a small initial population. Roles and locations change over the day; ambient Pals should complement rather than overwhelm the scene. Initial schedules are design data, not game AI.

## Full village functionality

WedgeVillage is a permanent, inhabited, protected settlement that exists independently of player construction or base ownership. It is a destination players can discover, revisit, trade in, and obtain quests from.

### Protected settlement
- A continuous protected boundary prevents hostile wild Pals and bandits from entering, spawning inside, or attacking residents through gaps. Gates and guards make the protection feel natural; the runtime mechanism must actually enforce it.
- Allow players, friendly residents and permitted friendly Pals through the boundary. Do not globally disable hostile encounters outside it.
- Handle hostile pursuit, edge cases at entrances, reloads and nearby spawn points. Preserve normal gameplay outside the village.
- Use visually appropriate stone walls, hedges, fences, gates and watch posts where they suit terrain; the exact architecture is subject to site selection. Protection can additionally use local spawn/AI rules if verified runtime APIs support them.

### Village population and services
- Named residents with homes, occupations, schedules, conversations and visible everyday activities. Include shopkeepers, guards, craftspeople, farmers, innkeeper and quest givers; roles may overlap.
- Functional general goods shop, materials/tool shop and a Pal-related supplies shop or trader (initial shop list is provisional). Merchants open a usable trade interaction, with prices, stock and safe handling of transactions. An inn and market act as social hubs.
- Quest givers offer original, repeatable or one-time tasks appropriate to the game, such as deliveries, gathering and helping residents. Track acceptance, progress, completion, rewards, and persistence. At least one quest chain should bring players back to the village.
- The village remains inhabited and services retain state when players leave and return. Players do not build or manage the settlement as a base.
- Start with a modest population and expand based on measured GPU/CPU performance, using distance-based NPC activity and reusable building assets. Provisional full village population and building counts are to be chosen after benchmarking.

### Functional acceptance
- **REQ-V01**: A player on a supported disposable save can discover the village without constructing it or claiming a base.
- **REQ-V02**: Test hostile wild Pals and bandits at every accessible entrance and representative perimeter points, including pursuit and reload; none enter or spawn within the protected area or harm its residents from outside. Verify friendly passage and normal hostile behavior outside the boundary.
- **REQ-V03**: Residents exist independently of the player and show scheduled activity, role-specific interaction and persistent identity across revisits/reloads.
- **REQ-V04**: Each initial shop supports an actual successful buy/sell flow as appropriate, including insufficient funds, out-of-stock handling and no duplicate currency/items.
- **REQ-V05**: At least three original quests are offered by village NPCs; complete a full accept/progress/turn-in/reward cycle, confirm state survives reload, and confirm one-time rewards cannot be duplicated.
- **REQ-V06**: Record a repeatable baseline vs village-enabled traversal benchmark, measuring median FPS, 1% lows, frame time and VRAM; tune toward the existing provisional performance target before expanding population. Record unmet targets honestly.
- **REQ-V07**: Installation/revisit/reload/removal on test saves are documented and leave ordinary surrounding gameplay functional.

These are release goals, not claims of current implementation. First prove the installed game supports required runtime mechanisms; do not choose cosmetic-only protection or UI-only shops as substitutes.

## Non-goals
- No requirement for the player to build the village.
- No copied layouts, proprietary assets or characters from other games.
- No extensive questline, large city, custom combat system or multiplayer support in the first technical prototype; functional shops, protection and quests remain mandatory for the finished village.
