# Game integration discovery

Record evidence before selecting a runtime implementation:

| Item | Status |
| --- | --- |
| Installed Palworld version / platform | v1.1.1.106792, Steam build 27405241 |
| Supported mod loader / version | UE4SS 4.0.0 (Okaetsu Palworld build) and PalSchema 0.6.73, both load |
| Asset authoring and packaging toolchain | Unverified; community docs name Unreal Engine 5.1 |
| World coordinate and placement API | Works: `UWorld` SpawnActor from Lua, coordinates in centimetres |
| NPC class, navigation and interaction API | NPC and shop purchases work; navigation and dialogue unverified |
| Save, persistence and removal behavior | Mod files remove cleanly; effect on saves unverified |

The test mod is in `poc/`. Full results: `../docs/modding-feasibility-audit.md`.
