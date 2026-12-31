"""Tests for tools/check_links.py heading slugs (issue #9)."""
import importlib.util
import tempfile
import unittest
from pathlib import Path

SPEC = importlib.util.spec_from_file_location(
    "check_links", Path(__file__).resolve().parent.parent / "tools" / "check_links.py"
)
check_links = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(check_links)


class SlugTest(unittest.TestCase):
    def test_em_dash_leaves_double_hyphen(self):
        # GitHub removes the em dash and turns each space into a hyphen.
        self.assertEqual(
            check_links.slug("Experiment 1 \u2014 improve a working baseline"),
            "experiment-1--improve-a-working-baseline",
        )

    def test_punctuation_removed_spaces_kept_as_hyphens(self):
        self.assertEqual(check_links.slug("Hello, World!"), "hello-world")
        self.assertEqual(check_links.slug("a  b"), "a--b")

    def test_duplicate_headings_get_numbered_anchors(self):
        with tempfile.TemporaryDirectory() as tmp:
            page = Path(tmp) / "page.md"
            page.write_text("## Setup\n\n## Setup\n\n## Setup\n", encoding="utf8")
            self.assertEqual(
                check_links.anchors(page), {"setup", "setup-1", "setup-2"}
            )


if __name__ == "__main__":
    unittest.main()
