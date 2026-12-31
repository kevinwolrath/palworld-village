# WedgeVillage proof of concept

Test-only mod for issue #2. Single-player, disposable worlds only.

## Reversible install plan (written before the first install)

1. Back up `%LOCALAPPDATA%\Pal\Saved` outside the game and cloud folders, and compare the copy with the original.
2. Record the SHA-256 of `Palworld-Win64-Shipping.exe`. It must be the same after removal.
3. `scripts/install.ps1` adds only `dwmapi.dll` and `ue4ss\` to `Pal\Binaries\Win64`. It stops if either already exists.
   No shipped file or `.pak` is changed.
4. Test only in a newly created world. Never open the original world while the mod is installed.
   On first start UE4SS itself also creates an empty `Pal\Content\Paks\LogicMods` folder.
5. `scripts/uninstall.ps1` removes those two items and the `LogicMods` folder if it is empty.
6. If anything touches the original save, close the game and restore the backup.

The download hashes are pinned in `install.ps1`. The Steam Workshop copy of UE4SS must not be active at the same
time: its author warns that loading two copies crashes the game.

## Contents

- `WedgeVillageSchema/`: PalSchema files for the shopkeeper, his stock and where he stands.
- `WedgeVillagePoC/`: Lua script that places a test wall and attaches the stock to the shopkeeper.

There is nothing to build. Download `UE4SS-Palworld.zip` and `PalSchema_0.6.73.zip` from the releases linked in the
audit, close Palworld, then run in PowerShell:

```powershell
scripts\install.ps1 -GameDir "<library>\steamapps\common\Palworld" -DownloadDir "<folder with both zips>"
scripts\uninstall.ps1 -GameDir "<library>\steamapps\common\Palworld"
```

The test site is on the starting plateau at X -346040, Y 263211. This is a test location, not the approved village site.

Known gap: the shop link was proven by running the same calls live. The version in `main.lua` has not yet been seen
working on its own.
