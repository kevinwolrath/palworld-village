# Installs UE4SS, PalSchema and the WedgeVillage proof of concept. Only adds files; refuses to overwrite.
param(
  [Parameter(Mandatory)] [string]$GameDir,      # ...\steamapps\common\Palworld
  [Parameter(Mandatory)] [string]$DownloadDir,  # holds the two release zips below
  [switch]$WithoutPalSchema
)
$ErrorActionPreference = 'Stop'
$win64 = Join-Path $GameDir 'Pal\Binaries\Win64'
$exe = Join-Path $win64 'Palworld-Win64-Shipping.exe'
if (-not (Test-Path $exe)) { throw "Palworld was not found in $GameDir" }
if (Get-Process 'Palworld-Win64-Shipping' -ErrorAction SilentlyContinue) { throw 'Close Palworld first.' }
foreach ($n in 'dwmapi.dll','ue4ss') {
  if (Test-Path (Join-Path $win64 $n)) { throw "$n already exists in Win64; not overwriting an existing mod setup." }
}
$zips = [ordered]@{
  'UE4SS-Palworld.zip'   = '442b24c696413a4309c8ab3320f3e4b783144ab326e241e021c790b94d4ce53d'  # Okaetsu/RE-UE4SS palworld-4.0.0
  'PalSchema_0.6.73.zip' = '782b3ffd36c5d5140c1d91460a988df1eec0f2a1984a1a5d6f91279cca7fca24'  # Okaetsu/PalSchema 0.6.73
}
foreach ($z in $zips.Keys) {
  if ((Get-FileHash (Join-Path $DownloadDir $z)).Hash -ne $zips[$z]) { throw "$z does not match the expected SHA-256." }
}
Expand-Archive (Join-Path $DownloadDir 'UE4SS-Palworld.zip') $win64
$mods = Join-Path $win64 'ue4ss\Mods'
if (-not $WithoutPalSchema) {
  Expand-Archive (Join-Path $DownloadDir 'PalSchema_0.6.73.zip') $mods
  Copy-Item (Join-Path $PSScriptRoot '..\WedgeVillageSchema') (Join-Path $mods 'PalSchema\mods') -Recurse
}
Copy-Item (Join-Path $PSScriptRoot '..\WedgeVillagePoC') $mods -Recurse
New-Item -ItemType File (Join-Path $mods 'WedgeVillagePoC\enabled.txt') | Out-Null
Write-Output "Installed. Game exe SHA-256: $((Get-FileHash $exe).Hash)"
