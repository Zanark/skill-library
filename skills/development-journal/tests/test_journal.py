from __future__ import annotations

import copy
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]


def module(name, file):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / file)
    value = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


renderer = module("render_journal", "render_journal.py")
auditor = module("audit_journal", "audit_journal.py")


class JournalTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.raw = json.loads((ROOT / "examples" / "manuscript.json").read_text(encoding="utf-8"))
        (self.root / "source-notes.md").write_bytes((ROOT / "examples" / "source-notes.md").read_bytes())

    def build(self, raw=None, name="edition"):
        manuscript = self.root / f"{name}.json"
        manuscript.write_text(json.dumps(raw or self.raw), encoding="utf-8")
        destination = self.root / name
        renderer.build(manuscript, self.root, destination)
        return destination

    def test_pdf_navigation_text_and_frozen_source(self):
        directory = self.build()
        result = auditor.audit(directory)
        self.assertEqual((result["entries"], result["timelineDestinations"], result["returnLinks"]), (4, 4, 4))
        manifest = json.loads((directory / "manifest.json").read_text())
        self.assertEqual(manifest["entryOrder"], ["draft-survives", "saved-was-not-saved", "a-quiet-place", "search-without-a-date"])
        (self.root / "source-notes.md").write_text("The live source changed.")
        self.assertEqual(auditor.audit(directory)["state"], "native-checks-passed")
        with self.assertRaises(FileExistsError):
            self.build()
        (directory / "sources" / "notes.md").write_text("changed")
        with self.assertRaisesRegex(ValueError, "mismatch"):
            auditor.audit(directory)

    def test_offset_order_and_whole_day_uncertainty(self):
        raw = copy.deepcopy(self.raw)
        raw["entries"][0]["when"] = "2026-01-08"
        raw["entries"][1]["when"] = "2026-01-08T07:00Z"
        raw["entries"][3]["when"] = "2026-01-08T13:00+01:00"
        _, entries, _ = renderer.validate(raw, self.root)
        self.assertEqual([row["id"] for row in entries], [
            "saved-was-not-saved", "draft-survives", "a-quiet-place", "search-without-a-date"])
        self.assertIn("time unknown", entries[2]["label"])
        raw["entries"][1]["when"] = "2026-01-08T07:00:00.1Z"
        _, entries, _ = renderer.validate(raw, self.root)
        entry = next(row for row in entries if row["id"] == "draft-survives")
        self.assertEqual(entry["label"], "2026-01-08 12:30:00.1+05:30")

    def test_invalid_inputs_fail_before_output(self):
        for field, value in [("when", "2026-01-08T10:05"), ("when", "2027-01-01"),
                             ("when", "2026-01-08T10:05+05:99"),
                             ("id", 'bad"><img'), ("paragraphs", []), ("heading", "")]:
            with self.subTest(field=field, value=value):
                raw = copy.deepcopy(self.raw)
                raw["entries"][0][field] = value
                with self.assertRaises(ValueError):
                    self.build(raw)
                self.assertFalse((self.root / "edition").exists())
        for path in ["..\\source-notes.md", "https://example.com/image.png", ".env", "social\\messages.json"]:
            with self.subTest(path=path):
                raw = copy.deepcopy(self.raw)
                raw["sources"][0]["path"] = path
                with self.assertRaises((ValueError, OSError)):
                    self.build(raw)
        raw = copy.deepcopy(self.raw)
        raw["entries"][0]["evidence"][0]["sourceId"] = "missing"
        with self.assertRaisesRegex(ValueError, "Unknown evidence"):
            renderer.validate(raw, self.root)

    def test_multipage_long_tokens_literal_markup_and_local_figure(self):
        raw = copy.deepcopy(self.raw)
        raw["entries"][1]["paragraphs"] += [
            '<img src="https://example.invalid/no-fetch.png"/> is literal text, not markup.',
            "LongToken" * 60,
            "The draft still cannot recover from a crash. " * 120,
        ]
        Image.new("RGB", (400, 180), "#cfddcb").save(self.root / "mock.png")
        raw["sources"].append({"id": "figure", "path": "mock.png", "description": "Synthetic test image."})
        raw["coverage"].append({"sourceId": "figure", "locator": "whole image", "entryIds": ["draft-survives"], "note": "Original test fixture."})
        raw["entries"][1]["evidence"].append({"sourceId": "figure", "locator": "whole image"})
        raw["entries"][1]["images"] = [{"sourceId": "figure", "caption": "Synthetic test figure, not an actual app.", "alt": "A plain sage rectangle."}]
        result = auditor.audit(self.build(raw))
        self.assertGreater(result["pages"], 6)

    def test_unknown_glyph_fails_visibly_without_ready_manifest(self):
        raw = copy.deepcopy(self.raw)
        raw["entries"][0]["paragraphs"].append("Unsupported character: \U0001f331")
        with self.assertRaisesRegex(ValueError, "lacks glyphs"):
            self.build(raw)
        self.assertFalse((self.root / "edition" / "manifest.json").exists())
        self.assertEqual(json.loads((self.root / "edition" / "review.json").read_text())["state"], "incomplete")


if __name__ == "__main__":
    unittest.main()
