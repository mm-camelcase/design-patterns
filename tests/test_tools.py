"""Tests for the two tools. Each one plants a fault in a copy of a pattern and expects it to be reported."""
import json
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import check  # noqa: E402
import readme  # noqa: E402


class Copy(unittest.TestCase):
    """A small copy of the repo with two patterns, so a test can break one without touching the real files."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        data = readme.index()
        data["patterns"] = [e for e in data["patterns"] if e["name"] in ("observer", "strategy")]
        (self.root / "patterns.json").write_text(json.dumps(data))
        for name in ("observer", "strategy"):
            shutil.copytree(ROOT / "patterns" / name, self.root / "patterns" / name)
        (self.root / "README.md").write_text("<!-- patterns:start -->\n<!-- patterns:end -->\n<!-- compare:start -->\n<!-- compare:end -->\n")
        for path, text in readme.wanted(self.root).items():
            path.write_text(text)

    def tearDown(self):
        self.tmp.cleanup()

    def problems(self):
        return check.check(self.root, run_programs=False)[0]


class CheckFindsFaults(Copy):
    def test_a_clean_copy_passes(self):
        self.assertEqual(self.problems(), [])

    def test_code_that_differs_from_the_page(self):
        file = self.root / "patterns/strategy/code/journey.py"
        file.write_text(file.read_text() + "# one more line\n")
        self.assertIn("journey.py is not the code the page shows", " ".join(self.problems()))

    def test_expected_output_that_differs_from_the_page(self):
        (self.root / "patterns/strategy/expected.txt").write_text("something else\n")
        self.assertIn("expected.txt is not the output the page shows", " ".join(self.problems()))

    def test_a_missing_still(self):
        (self.root / "patterns/observer/steps/3.png").unlink()
        self.assertIn("steps/3.png is missing", " ".join(self.problems()))

    def test_a_page_with_its_own_styles(self):
        page = self.root / "patterns/strategy/page/index.html"
        page.write_text(page.read_text().replace("<style>", "<style>body{color:red}", 1))
        self.assertIn("styles or markup differ", " ".join(self.problems()))

    def test_a_readme_edited_by_hand(self):
        file = self.root / "patterns/observer/README.md"
        file.write_text(file.read_text() + "\nA line typed by hand.\n")
        self.assertIn("patterns/observer/README.md: out of date", " ".join(self.problems()))

    def test_a_folder_with_no_line_in_the_index(self):
        shutil.copytree(self.root / "patterns/observer", self.root / "patterns/visitor")
        self.assertIn("visitor: has a folder but no line in patterns.json", self.problems())

    def test_a_named_command_replaces_the_default(self):
        folder = self.root / "patterns/strategy/code"
        with mock.patch.dict(os.environ, {"JAVA": "/opt/jdk/bin/java"}):
            self.assertEqual(check.command("java", folder, "Journey.java", False), ["/opt/jdk/bin/java", str(folder / "Journey.java")])

    def test_the_images_get_the_code_folder_and_no_network(self):
        folder = self.root / "patterns/strategy/code"
        with mock.patch.dict(os.environ, {}, clear=True):
            args = check.command("node", folder, "journey.mjs", True)
        self.assertEqual(args[-3:], ["node:26", "node", "/c/journey.mjs"])
        self.assertIn("none", args)
        self.assertIn(f"{folder}:/c:ro", args)


class ReadmeWords(Copy):
    def test_every_word_of_a_step_reaches_the_readme(self):
        _, page = readme.page_data(self.root / "patterns/observer")
        text = (self.root / "patterns/observer/README.md").read_text()
        for beat in page["beats"]:
            self.assertIn(beat["text"], text)
        self.assertIn(page["definition"], text)

    def test_the_code_in_the_readme_is_the_file(self):
        text = (self.root / "patterns/strategy/README.md").read_text()
        self.assertIn((self.root / "patterns/strategy/code/Journey.java").read_text().rstrip("\n"), text)

    def test_a_heading_gets_a_full_stop_once(self):
        self.assertEqual(readme.sentence("Swap the rule"), "Swap the rule.")
        self.assertEqual(readme.sentence("Which is which?"), "Which is which?")

    def test_the_front_page_lists_each_pattern_once(self):
        top = (self.root / "README.md").read_text()
        self.assertEqual(top.count('<a href="patterns/observer/"><strong>Observer</strong></a>'), 1)
        self.assertEqual(top.count("| [Strategy](patterns/strategy/) |"), 1)

    def test_a_front_page_without_its_markers_is_refused(self):
        (self.root / "README.md").write_text("no markers here\n")
        with self.assertRaises(ValueError):
            readme.wanted(self.root)


if __name__ == "__main__":
    unittest.main()
