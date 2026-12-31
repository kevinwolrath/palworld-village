import copy
import json
import unittest
from pathlib import Path
from tools.validate_village import validate

ROOT = Path(__file__).resolve().parents[1]

class ManifestTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "village" / "manifest.json").read_text(encoding="utf-8"))

    def test_seed_manifest(self):
        self.assertEqual(validate(self.data), [])

    def test_duplicate_location(self):
        self.data["locations"].append(copy.deepcopy(self.data["locations"][0]))
        self.assertTrue(any("duplicate location" in e for e in validate(self.data)))

    def test_unknown_schedule_destination(self):
        self.data["residents"][0]["schedule"][0]["location"] = "missing"
        self.assertTrue(any("unknown schedule location" in e for e in validate(self.data)))

    def test_invalid_schedule(self):
        self.data["residents"][0]["schedule"][1]["hour"] = 0
        self.assertTrue(any("invalid schedule hour" in e for e in validate(self.data)))

    def test_budget(self):
        self.data["limits"]["residents"] = 0
        self.assertTrue(any("residents limit exceeded" in e for e in validate(self.data)))

    def test_invalid_coordinates(self):
        self.data["locations"][0]["x"] = "0"
        self.assertTrue(any("invalid x coordinate" in e for e in validate(self.data)))

if __name__ == "__main__":
    unittest.main()
