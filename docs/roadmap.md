# Roadmap

## M0 — scaffold
Maintain engine-neutral data, validation and an original design.

## M1 — modding feasibility
- Identify current game version, supported toolchain and asset-use constraints.
- Document the installation and removal steps.
- In a disposable save, place one original test structure and one NPC in a safe location.
- Record camera/location, runtime logs, save behavior and baseline performance.
- Stop before building the full town if the placement or NPC approach is not viable.

## M2 — village greybox
Choose a suitable location after checking terrain, navigation, existing spawns, access routes and conflicts. Place the reusable building kit, paths and square; verify walkability and navigation.

## M3 — protected living village
Implement the protected boundary and confirm wild Pals and bandits cannot enter or spawn within it. Verify friendly access and ordinary outside gameplay. Implement resident roles, schedules, interactions and distance-based activity. Add a small number of ambient Pals only after the resident prototype works.

## M3b — shops and quests
Implement functioning shop transactions, stock and persistence, plus original quests from resident quest givers. Exercise full quest lifecycle, rewards and reload behavior.

## M4 — art and optimization
Replace greybox assets with original or licensed modular art, add collision/LOD, profile a repeatable walking route, reduce costly actors/materials, and package for test installation.

## M5 — playable release
Validate all functional acceptance requirements in design.md, clean installation, loading, revisiting, removal, and compatibility with the documented game version.
