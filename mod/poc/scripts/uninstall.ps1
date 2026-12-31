# Removes exactly what install.ps1 added. Logs are copied to -KeepLogs first when given.
param([Parameter(Mandatory)] [string]$GameDir, [string]$KeepLogs)
$ErrorActionPreference = 'Stop'
$win64 = Join-Path $GameDir 'Pal\Binaries\Win64'
if (Get-Process 'Palworld-Win64-Shipping' -ErrorAction SilentlyContinue) { throw 'Close Palworld first.' }
if (-not (Test-Path (Join-Path $win64 'ue4ss\Mods\WedgeVillagePoC'))) { throw 'This is not the setup made by install.ps1; nothing removed.' }
if ($KeepLogs) { Copy-Item (Join-Path $win64 'ue4ss\UE4SS.log') $KeepLogs -ErrorAction SilentlyContinue }
Remove-Item (Join-Path $win64 'ue4ss') -Recurse -Force
Remove-Item (Join-Path $win64 'dwmapi.dll') -Force
# UE4SS's BPModLoaderMod creates this folder on first start. Only remove it when it is empty.
$logic = Join-Path $GameDir 'Pal\Content\Paks\LogicMods'
if ((Test-Path $logic) -and -not (Get-ChildItem $logic -Force)) { Remove-Item $logic }
Write-Output "Removed. Game exe SHA-256: $((Get-FileHash (Join-Path $win64 'Palworld-Win64-Shipping.exe')).Hash)"
