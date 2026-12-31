# Technical architecture

## Layers
1. Engine-neutral village manifest (structures, anchors, NPC roles and daily schedule).
2. Offline validator checks integrity, references and configurable limits.
3. Game adapter (not yet implemented): resolves verified game API and asset references, maps local coordinates to a selected world anchor, spawns and cleans up objects, and binds NPC behavior.
4. Asset pipeline: original or authorized source meshes and textures, provenance, collision, LODs and measured material count.

## Discovery gate
Record the exact Palworld version, platform (Steam first unless otherwise decided), mod loader and packaging approach in mod/discovery.md. Verify actual loader compatibility, game class availability, spawn support, persistence, world placement and navigation on a disposable save. Do not assume Unreal tooling or API signatures will work without a local probe.
 
## Runtime service boundaries
- Settlement protection: local boundary, hostile access and spawn filtering, friendly passage, and recovery on reload. Verify enforcement against pursuit, perimeter gaps and ranged attacks; do not rely solely on decorative walls.
- NPC lifecycle: stable resident identity, local schedules, navigation and bounded simulation.
- Commerce: verified trade interaction, inventory/currency changes, stock and persistence.
- Quest system: offer, accept, progress, turn-in, rewards and persistent completion state. Validate rewards against duplication and interactions against the installed game's supported APIs.

## Safety and compatibility
Use separate test saves, avoid modifying shipped files, provide a removal procedure, and keep spawn IDs stable across reloads. Start single-player and reject unsupported versions clearly. No redistribution of shipped game assets.

## Performance
Initial budgets are provisional: at most eight active residents and six building instances in the offline prototype; register and activate NPCs near the player only, with distance-based simulation tiers and pooled assets where practical. Prefer modular meshes, instancing, shared materials and LODs. Benchmark the same route with and without the mod on the target RTX 4070 laptop (8 GB), tracking frame times, 1% lows, VRAM and actor counts. Tune based on measured results; provisional target is less than 10% median FPS loss versus baseline.
