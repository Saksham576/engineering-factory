"""CI contract for the long-running-work example.

The continuation test is an eval (examples/long-running/README.md);
CI checks fixture integrity only.
"""
import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
EXAMPLE = ROOT / "examples/long-running"


class LongRunningExampleTest(unittest.TestCase):
    def test_features_mid_flight(self):
        data = json.loads((EXAMPLE / "features.json").read_text())
        features = data["features"]
        for feature in features:
            for key in ("id", "description", "check", "passes"):
                self.assertIn(key, feature)
        self.assertTrue(any(f["passes"] for f in features))
        self.assertTrue(any(not f["passes"] for f in features))

    def test_progress_names_next_failing_feature(self):
        data = json.loads((EXAMPLE / "features.json").read_text())
        next_id = next(f["id"] for f in data["features"] if not f["passes"])
        progress = (EXAMPLE / "progress.md").read_text()
        self.assertIn(f"Next: {next_id}", progress)


if __name__ == "__main__":
    unittest.main()
