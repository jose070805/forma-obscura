"""Run with python -m unittest discover -s tests from the repository root."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1] / "skills" / "forma-obscura"
SCRIPT = SKILL / "scripts" / "pick.py"


class CatalogTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name) / "试排 Studies"
        self.folder.mkdir()
        self.env = {**os.environ, "FORMA_OBSCURA_LIBRARY": ""}

    def run_pick(self, *args, code=0):
        result = subprocess.run(
            [sys.executable, "-X", "utf8", str(SCRIPT), *map(str, args)],
            cwd=self.folder, env=self.env, capture_output=True, encoding="utf-8"
        )
        self.assertEqual(result.returncode, code, result.stderr or result.stdout)
        if result.stdout:
            return json.loads(result.stdout)
        self.assertTrue(result.stderr)

    def catalog(self, **kwargs):
        entry = dict(id="X0", name="左栏", tags=["留白"], **kwargs)
        (self.folder / "assets.json").write_text(
            json.dumps({"design_notes": [entry]}), encoding="utf-8-sig"
        )
        self.env["FORMA_OBSCURA_LIBRARY"] = str(self.folder)

    def test_studies(self):
        self.assertEqual(self.run_pick("--check"),
                         dict(entries=8, checked=4, hashed=4, failed=[]))
        for k, term, key in [("notes", "负空间", "FO01"), ("colors", "dusk", "FO02"),
                             ("fonts", "mixed type", "FO03"), ("motion", "重复", "FO04")]:
            r = self.run_pick("-k", k, term)["results"][0]
            self.assertEqual(r["id"], key)
            self.assertTrue(ET.parse(r["preview"]).getroot().tag.endswith("svg"))

    def test_lettering(self):
        result = self.run_pick("-k", "lettering", "连笔")
        self.assertEqual(result["results"][0]["id"], "HZ02")
        self.assertIn("走之底", result["results"][0]["suggested_use"])

    def test_ranking(self):
        self.assertEqual(self.run_pick("spacing", "fo04", "-n", "1")["results"][0]["id"], "FO04")
        self.assertFalse(self.run_pick("invalid-query-xyz")["matches"])
        self.assertEqual(len(self.run_pick("FO02")["results"][0]["hex"]), 5)

    def test_text_only_and_override(self):
        self.catalog()
        self.assertEqual(self.run_pick("留白")["results"][0]["id"], "X0")
        self.assertEqual(self.run_pick("--check")["checked"], 0)
        self.assertEqual(self.run_pick("--root", SKILL / "references", "--check")["hashed"], 4)

    def test_image_changes(self):
        self.catalog(preview="study.png", sha256="0" * 64)
        self.assertEqual(self.run_pick("--check", code=1)["failed"], ["study.png"])
        (self.folder / "study.png").write_bytes(b"changed content")
        self.assertEqual(self.run_pick("--check", code=1)["failed"], ["study.png"])

    def test_inbox(self):
        same = SKILL / "references" / "plates" / "return.svg"
        (self.folder / "renamed.svg").write_bytes(same.read_bytes())
        (self.folder / "new.png").write_bytes(b"not in the catalog")
        self.assertEqual(self.run_pick("--new", "--source", self.folder)["unindexed"], ["new.png"])
        self.run_pick("--new", code=2)

    def test_reject_paths_outside_library(self):
        for path in ("../outside.png", "/outside.png", "images/../../file.png",
                     "https://example.org/image.png"):
            self.catalog(preview=path)
            self.run_pick("--check", code=1)
            self.run_pick("X0", code=1)
