"""README's first-success commands must keep working exactly as printed."""
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPECTED = [
    "python3 tools/confirm.py examples/lab/plan.json",
    "python3 tools/confirm.py examples/lab/plan.json examples/lab/pairs.csv",
]


def readme_commands():
    text = (ROOT / "README.md").read_text(encoding="utf8")
    return [line.strip() for line in text.splitlines()
            if line.strip().startswith("python3 tools/confirm.py")]


def run(command):
    argv = [sys.executable, *command.split()[1:]]
    result = subprocess.run(argv, cwd=ROOT, capture_output=True, text=True,
                            timeout=60)
    assert result.returncode == 0, result.stdout + result.stderr
    return result.stdout


class FirstSuccessTest(unittest.TestCase):
    def test_readme_prints_exactly_the_two_commands(self):
        self.assertEqual(readme_commands(), EXPECTED)

    def test_preview_states_the_frozen_rule(self):
        out = run(EXPECTED[0])
        self.assertIn("Require 12 of 16 gains above 3%", out)
        self.assertIn("Keep the baseline after 5 misses", out)
        self.assertNotIn("DISCUSS", out)

    def test_paired_results_reach_discuss(self):
        out = run(EXPECTED[1])
        self.assertIn("DISCUSS", out)
        self.assertIn("12 above 3% gain, 12 required", out)
        self.assertIn("failed checks 0", out)


if __name__ == "__main__":
    unittest.main()
