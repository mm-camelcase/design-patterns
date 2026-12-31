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
import home  # noqa: E402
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
        shutil.copytree(ROOT / "docs", self.root / "docs")
        (self.root / "README.md").write_text("![The metro map](docs/readme/metro-map.png)\n<!-- patterns:start -->\n<!-- patterns:end -->\n<!-- compare:start -->\n<!-- compare:end -->\n")
        for path, text in readme.wanted(self.root).items():
            path.write_text(text)
        (self.root / ".nojekyll").write_text("")
        (self.root / "index.html").write_text(home.home(self.root))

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


class LiveSite(Copy):
    def test_the_home_page_has_one_card_for_each_pattern(self):
        page = (self.root / "index.html").read_text()
        self.assertEqual(page.count('class="card"'), 2)
        self.assertEqual(page.count('<button type="button" data-kind="behavioural" aria-pressed="false">Behavioural<span>2</span></button>'), 1)
        self.assertEqual(page.count('<section data-kind="behavioural">'), 1)
        self.assertEqual(page.count('href="patterns/observer/page/index.html"'), 1)

    def test_a_home_page_edited_by_hand_is_reported(self):
        path = self.root / "index.html"
        path.write_text(path.read_text().replace("Design patterns", "Patterns", 1))
        self.assertIn("index.html: out of date", " ".join(self.problems()))

    def test_a_page_with_no_way_back_is_reported(self):
        page = self.root / "patterns/strategy/page/index.html"
        page.write_text(check.HOME_LINK.sub('href="#"', page.read_text()))
        self.assertIn("needs one link back to its own kind", " ".join(self.problems()))

    def test_a_way_back_to_the_wrong_kind_is_reported(self):
        page = self.root / "patterns/strategy/page/index.html"
        page.write_text(page.read_text().replace("index.html#behavioural", "index.html#structural"))
        self.assertIn("strategy: the page needs one link back to its own kind", " ".join(self.problems()))

    def test_a_code_link_to_another_pattern_is_reported(self):
        page = self.root / "patterns/strategy/page/index.html"
        page.write_text(page.read_text().replace('/tree/main/patterns/strategy"', '/tree/main/patterns/observer"'))
        self.assertIn("code link does not point to its own folder", " ".join(self.problems()))

    def test_a_missing_nojekyll_is_reported(self):
        (self.root / ".nojekyll").unlink()
        self.assertIn(".nojekyll is missing", " ".join(self.problems()))

    def test_each_still_links_to_the_live_page_at_its_step(self):
        text = (self.root / "patterns/observer/README.md").read_text()
        site = readme.index(self.root)["site"]
        for step in range(1, 7):
            self.assertIn(f'<a href="{site}patterns/observer/page/#beat={step - 1}"><img src="steps/{step}.png"', text)


class MapOnTheReadme(Copy):
    def drawn(self):
        return self.root / "docs/readme/metro-map.svg"

    def test_a_pattern_the_map_does_not_name_is_reported(self):
        self.drawn().write_text(self.drawn().read_text().replace(">STRATEGY<", ">STRATEGIES<"))
        self.assertIn("strategy: the map in docs/readme/metro-map.svg must name it once", self.problems())

    def test_a_map_with_a_link_in_it_is_reported(self):
        self.drawn().write_text(self.drawn().read_text().replace("</svg>", '<a href="https://example.com">x</a></svg>'))
        self.assertIn("the map is a plain picture", " ".join(self.problems()))

    def test_a_picture_that_is_not_the_map_is_reported(self):
        shutil.copy(self.root / "patterns/observer/steps/1.png", self.root / "docs/readme/metro-map.png")
        self.assertIn("metro-map.png: not the map at twice its drawn size", " ".join(self.problems()))

    def test_a_missing_picture_is_reported(self):
        (self.root / "docs/readme/metro-map.png").unlink()
        self.assertIn("the README's map needs both", " ".join(self.problems()))

    def test_a_readme_without_the_map_is_reported(self):
        page = self.root / "README.md"
        page.write_text(page.read_text().replace("metro-map.png", "other.png"))
        self.assertIn("README.md: does not show the map", " ".join(self.problems()))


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
