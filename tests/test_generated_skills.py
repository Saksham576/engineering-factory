"""Generated skill copies must match their canonical source.

Edit skills/<name>/SKILL.md or skills/clients/<client>.yaml, then run
python3 tools/generate_skills.py and commit both.
"""
import importlib.util
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location(
    "generate_skills", ROOT / "tools/generate_skills.py")
generate_skills = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(generate_skills)


class GeneratedSkillsTest(unittest.TestCase):
    def test_generated_copies_match_source(self):
        for rel, expected in sorted(generate_skills.render_all(ROOT).items()):
            path = ROOT / rel
            self.assertTrue(path.exists(), f"missing generated file: {rel}")
            self.assertEqual(
                path.read_text(), expected,
                f"{rel} drifted from skills/ source; "
                "run python3 tools/generate_skills.py")


if __name__ == "__main__":
    unittest.main()
