# WedgeVillage

An original, walkable settlement added to Palworld's open world, populated by NPCs and Pals, with functional shops, quest givers and a protected settlement boundary that excludes hostile wild creatures and bandits. The player discovers an existing community rather than constructing a base.

## Direction

- Compact late-medieval / early-Victorian-inspired architecture: stone foundations, brick workshops, timber shopfronts, slate roofs, a market square and winding lanes.
- Original layout and identity; no copied town, characters or assets from another game.
- Residents with recognizable roles and daily routines, shopkeepers, guards, and quest givers.
- A protected settlement with functional trading, quests and persistent NPC interactions.
- Build on verified Palworld modding capabilities and legally usable, original or licensed assets.
- Prioritize stable frame times on an RTX 4070 laptop (8 GB VRAM); scale population and decoration before increasing footprint.

## Project structure

- `docs/` — design, architecture, discovery and implementation roadmap.
- `village/` — engine-neutral settlement and resident data.
- `assets/` — original asset inventory and provenance.
- `mod/` — game integration: discovery notes and the test mod.
- `tools/` and `tests/` — offline validation of settlement data.

## Quick start

Requires Python 3.10+ (no external Python dependencies).

```sh
python -m unittest discover -s tests -v
python tools/validate_village.py
```

The first milestone is a reversible in-game proof of concept: establish a supported mod-loading path for the installed game version, then place one original structure and one resident in a test location. A test mod in `mod/poc` places a wall and a named shopkeeper. Trading worked in a live test, but the packaged shop fix, quests, protection and performance are untested. See the [feasibility audit](docs/modding-feasibility-audit.md).

See [village design](docs/design.md), [technical approach](docs/architecture.md), and [roadmap](docs/roadmap.md).
