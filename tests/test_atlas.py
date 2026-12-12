"""The project atlas: the data is valid, private things stay private, and the
README index is exactly what the generator writes.

    python -m unittest discover tests
"""
import copy
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "scripts"))

import build_atlas  # noqa: E402
import build_covers  # noqa: E402

DATA = build_atlas.load()
# Words that must never reach the public page: private people, money, credentials.
PRIVATE = ["Clarisse", "password", "mot de passe", "€", "@gmail", "Papa", "SIRET"]


class Data(unittest.TestCase):
    def test_validates(self):
        build_atlas.validate(copy.deepcopy(DATA))

    def test_rejects_repo_link_on_closed_source(self):
        d = copy.deepcopy(DATA)
        closed = next(p for p in d["projects"] if not p.get("open"))
        closed.setdefault("links", {})["repo"] = "https://github.com/x/y"
        with self.assertRaises(ValueError):
            build_atlas.validate(d)

    def test_rejects_unknown_status(self):
        d = copy.deepcopy(DATA)
        d["projects"][0]["status"] = "shipped-ish"
        with self.assertRaises(ValueError):
            build_atlas.validate(d)

    def test_rejects_duplicate_slug(self):
        d = copy.deepcopy(DATA)
        d["projects"].append(copy.deepcopy(d["projects"][0]))
        with self.assertRaises(ValueError):
            build_atlas.validate(d)

    def test_creative_and_technical_lanes_come_first(self):
        lanes = [l["id"] for l in DATA["lanes"]]
        self.assertEqual(lanes[:2], ["systems", "creative"])

    def test_nothing_private_in_the_data(self):
        text = (ROOT / "assets" / "projects.json").read_text(encoding="utf-8")
        for word in PRIVATE:
            self.assertNotIn(word, text, word)


class Outputs(unittest.TestCase):
    def test_svg_is_deterministic_and_complete(self):
        a, b = build_atlas.svg(DATA), build_atlas.svg(copy.deepcopy(DATA))
        self.assertEqual(a, b)
        for p in DATA["projects"]:
            self.assertIn(build_atlas.escape(p["name"]), a)
        self.assertNotIn("—", a)  # em dash renders unevenly in system fonts

    def test_committed_svg_matches_the_data(self):
        self.assertEqual((ROOT / "assets" / "atlas.svg").read_text(encoding="utf-8"),
                         build_atlas.svg(DATA))

    def test_readme_index_matches_the_data(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertEqual(build_atlas.splice(readme, build_atlas.index_md(DATA)), readme)

    def test_closed_source_never_links_to_a_repo(self):
        block = build_atlas.index_md(DATA)
        for p in DATA["projects"]:
            if not p.get("open"):
                self.assertNotIn(f"github.com/martinbouvet2000-tech/{p['slug']})", block)

    def test_covers_match_their_files(self):
        for p in build_covers.PROJECTS:
            path = ROOT / "assets" / "covers" / f"{p['slug']}.svg"
            self.assertEqual(path.read_text(encoding="utf-8"), build_covers.cover(p), p["slug"])


if __name__ == "__main__":
    unittest.main()
