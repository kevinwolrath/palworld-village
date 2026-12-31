"""Offline checks of tools/poc.py. They say nothing about behaviour in Palworld."""
import struct
import tempfile
import unittest
from pathlib import Path

from tools import poc


class PocTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.steam = Path(temp.name)
        self.game = self.steam / "steamapps/common/Palworld"
        exe = self.game / poc.EXE
        exe.parent.mkdir(parents=True)
        head = bytearray(64)
        head[:2] = b"MZ"
        struct.pack_into("<I", head, 60, 64)
        exe.write_bytes(bytes(head) + b"PE\0\0" + struct.pack("<H", 0x8664))
        (self.steam / "steamapps/appmanifest_1623730.acf").write_text(
            '"AppState"\n{\n "installdir"  "Palworld"\n "buildid"  "123"\n}\n')
        self.root = self.game / "Pal/Binaries/Win64/ue4ss"
        (self.root / "Mods/OtherMod").mkdir(parents=True)
        (self.root / "Mods/mods.txt").write_text("OtherMod : 1\n")
        (self.root / "UE4SS.dll").write_bytes(b"")

    def tree(self):
        return {p.relative_to(self.game): p.read_bytes() if p.is_file() else None
                for p in self.game.rglob("*")}

    def test_find_and_inventory(self):
        self.assertEqual(poc.find_game(self.steam), self.game)
        facts = poc.inventory(self.game)
        self.assertEqual(facts["steam_build_id"], "123")
        self.assertEqual(facts["architecture"], "x86-64")
        self.assertIn("OtherMod", facts["ue4ss"][0]["mods"])
        self.assertNotIn(str(self.steam), str(facts))

    def test_install_then_uninstall_restores_everything(self):
        before = self.tree()
        poc.install(self.game)
        self.assertTrue((self.root / "Mods" / poc.MOD / "Scripts/main.lua").is_file())
        poc.uninstall(self.game)
        self.assertEqual(self.tree(), before)

    def test_uninstall_keeps_unknown_files(self):
        target = poc.install(self.game)
        (target / "notes.txt").write_text("mine")
        with self.assertRaises(poc.PocError):
            poc.uninstall(self.game)
        self.assertTrue((target / "Scripts/main.lua").is_file())

    def test_install_needs_exactly_one_loader(self):
        other = self.game / "Mods/NativeMods/UE4SS"
        other.mkdir(parents=True)
        (other / "UE4SS.dll").write_bytes(b"")
        with self.assertRaises(poc.PocError):
            poc.install(self.game)
        (other / "UE4SS.dll").unlink()
        (self.root / "UE4SS.dll").unlink()
        with self.assertRaises(poc.PocError):
            poc.install(self.game)

    def test_check_log(self):
        (self.root / "UE4SS.log").write_text(f"x\n[{poc.MOD}] loaded\n")
        self.assertEqual(poc.check_log(self.game), [f"[{poc.MOD}] loaded"])


if __name__ == "__main__":
    unittest.main()
