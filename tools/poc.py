"""Inventory a Palworld install and add/remove the WedgeVillage loader probe.

  python tools/poc.py inventory [--game DIR]
  python tools/poc.py install   [--game DIR]
  python tools/poc.py uninstall [--game DIR]
  python tools/poc.py check-log [--game DIR]

Only `install` and `uninstall` write, and only inside one new folder,
<UE4SS>/Mods/WedgeVillagePoc. mods.txt, saves and game files are never changed.
"""
import argparse
import json
import re
import struct
import sys
from pathlib import Path

APP_ID = "1623730"
MOD = "WedgeVillagePoc"
SOURCE = Path(__file__).resolve().parents[1] / "mod" / "poc" / MOD
EXE = Path("Pal/Binaries/Win64/Palworld-Win64-Shipping.exe")
# Manual layouts first, then the location used by the official mod loader.
UE4SS_ROOTS = ("Pal/Binaries/Win64/ue4ss", "Pal/Binaries/Win64", "Mods/NativeMods/UE4SS")


class PocError(Exception):
    pass


def steam_root():
    if sys.platform != "win32":
        return None
    import winreg
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Valve\Steam") as key:
            return Path(winreg.QueryValueEx(key, "SteamPath")[0])
    except OSError:
        return None


def find_game(steam):
    """Follow Steam's own library list to the installed game folder."""
    if steam is None:
        raise PocError("Steam not found; pass --game")
    libraries = [steam]
    vdf = steam / "steamapps" / "libraryfolders.vdf"
    if vdf.is_file():
        paths = re.findall(r'"path"\s+"([^"]+)"', vdf.read_text(encoding="utf-8"))
        libraries += [Path(p.replace("\\\\", "\\")) for p in paths]
    for library in libraries:
        manifest = library / "steamapps" / f"appmanifest_{APP_ID}.acf"
        if manifest.is_file():
            name = acf_value(manifest, "installdir")
            if name:
                return library / "steamapps" / "common" / name
    raise PocError("Palworld is not in any Steam library; pass --game")


def acf_value(path, key):
    match = re.search(rf'"{key}"\s+"([^"]*)"', path.read_text(encoding="utf-8"))
    return match.group(1) if match else None


def architecture(exe):
    with exe.open("rb") as handle:
        head = handle.read(64)
        if len(head) < 64 or head[:2] != b"MZ":
            return "not a PE file"
        handle.seek(struct.unpack_from("<I", head, 60)[0])
        signature = handle.read(6)
    if len(signature) < 6 or signature[:4] != b"PE\0\0":
        return "not a PE file"
    machine = struct.unpack_from("<H", signature, 4)[0]
    return {0x8664: "x86-64", 0x14C: "x86", 0xAA64: "arm64"}.get(machine, hex(machine))


def ue4ss_roots(game):
    # Require the DLL: a leftover Mods folder does not mean the loader is there.
    return [game / r for r in UE4SS_ROOTS if (game / r / "UE4SS.dll").is_file()]


def single_ue4ss(game):
    roots = ue4ss_roots(game)
    if not roots:
        raise PocError("UE4SS.dll not found; install the loader first (see mod/poc/README.md)")
    if len(roots) > 1:
        raise PocError("more than one UE4SS install found; remove the unused one first")
    return roots[0]


def names(folder, pattern="*"):
    return sorted(p.name for p in folder.glob(pattern)) if folder.is_dir() else []


def inventory(game):
    """Return facts with game-relative paths only, so output is safe to commit."""
    acf = game.parent.parent / f"appmanifest_{APP_ID}.acf"
    exe = game / EXE
    paks = game / "Pal/Content/Paks"
    return {
        "distribution": "Steam" if acf.is_file() else "unknown (no Steam manifest)",
        "steam_build_id": acf_value(acf, "buildid") if acf.is_file() else None,
        "executable": EXE.as_posix() if exe.is_file() else None,
        "architecture": architecture(exe) if exe.is_file() else None,
        "ue4ss": [
            {"root": root.relative_to(game).as_posix(), "mods": names(root / "Mods")}
            for root in ue4ss_roots(game)
        ],
        "logic_mods": names(paks / "LogicMods"),
        "pak_mods": names(paks / "~mods") + names(paks / "~WorkshopMods"),
        "official_loader_config": (game / "Mods/PalModSettings.ini").is_file(),
    }


def payload():
    files = {p.relative_to(SOURCE): p.read_bytes() for p in SOURCE.rglob("*") if p.is_file()}
    files[Path("enabled.txt")] = b""  # documented UE4SS switch; avoids editing mods.txt
    return files


def install(game):
    target = single_ue4ss(game) / "Mods" / MOD
    if target.exists():
        raise PocError(f"{MOD} is already installed; uninstall it first")
    for relative, content in payload().items():
        destination = target / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(content)
    return target


def uninstall(game):
    target = single_ue4ss(game) / "Mods" / MOD
    if not target.is_dir():
        raise PocError(f"{MOD} is not installed")
    expected = payload()
    for path in target.rglob("*"):
        if path.is_file() and expected.get(path.relative_to(target)) != path.read_bytes():
            raise PocError(f"refusing to delete unrecognised file: {path.relative_to(target)}")
    for path in sorted(target.rglob("*"), reverse=True):
        path.rmdir() if path.is_dir() else path.unlink()
    target.rmdir()
    return target


def check_log(game):
    log = single_ue4ss(game) / "UE4SS.log"
    if not log.is_file():
        raise PocError("UE4SS.log not found; start the game once")
    lines = log.read_text(encoding="utf-8", errors="replace").splitlines()
    return [line for line in lines if f"[{MOD}]" in line]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("action", choices=("inventory", "install", "uninstall", "check-log"))
    parser.add_argument("--game", type=Path, help="Palworld folder; default: found through Steam")
    args = parser.parse_args(argv)
    try:
        game = args.game or find_game(steam_root())
        if not game.is_dir():
            raise PocError("game folder does not exist")
        if args.action == "inventory":
            print(json.dumps(inventory(game), indent=2))
        elif args.action == "check-log":
            lines = check_log(game)
            print("\n".join(lines) or "no probe lines in UE4SS.log")
            return 0 if lines else 1
        else:
            target = (install if args.action == "install" else uninstall)(game)
            print(f"{args.action}ed {target.relative_to(game).as_posix()}")
    except (PocError, OSError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
