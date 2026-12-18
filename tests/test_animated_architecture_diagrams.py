import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
from xml.etree import ElementTree
import zipfile


SKILL = Path(__file__).resolve().parents[1] / "skills" / "animated-architecture-diagrams"
with patch.object(sys, "path", [str(SKILL / "scripts"), *sys.path]):
    import diagram_model
    import render_diagrams


def build_example(name, output, archive=None):
    source = SKILL / "examples" / f"{name}.json"
    model, sheets, digest = diagram_model.read_model(source)
    icons = diagram_model.official_icons(sheets, archive)
    return render_diagrams.build(sheets, model, digest, icons, output)


class AnimatedDiagramTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((SKILL / "examples" / "reading-room.json").read_text(encoding="utf-8"))

    def test_requires_explanation_and_rejects_short_approach(self):
        node = self.data["sheets"][0]["nodes"][0]
        owner = node.pop("owner")
        with self.assertRaisesRegex(ValueError, "Missing fields:.*owner"):
            diagram_model.validate(self.data)
        node["owner"] = owner
        self.data["sheets"][0]["edges"][0]["points"] = [
            [247, 328], [300, 328], [300, 310], [328, 310], [328, 328], [348, 328]
        ]
        with self.assertRaisesRegex(ValueError, "straight before the arrowhead"):
            diagram_model.validate(self.data)

    def test_bundles_cannot_mix_kinds_or_release_early(self):
        merge = self.data["sheets"][1]["edges"][3]
        merge["kind"] = "permission"
        with self.assertRaisesRegex(ValueError, "incompatible wire kinds"):
            diagram_model.validate(self.data)
        merge["kind"] = "data"
        normal_merge = self.data["flows"][1]["steps"]
        normal_merge[1]["waves"][0] = ["when", "where", "wanted", "combined"]
        normal_merge[2]["waves"] = [["known"]]
        with self.assertRaisesRegex(ValueError, "cannot release output before every input arrives"):
            diagram_model.validate(self.data)

    def test_crossing_gaps_do_not_create_clickable_hidden_stems(self):
        edges = {"access": {"from": "a", "to": "b", "kind": "permission"},
                 "record": {"from": "c", "to": "d", "kind": "data"}}
        paths = {"access": [(50, 180), (210, 180)], "record": [(120, 110), (120, 290)]}
        gaps = diagram_model.check_crossings(edges, paths, {})
        self.assertEqual(gaps, {"access": [(120, 180)]})
        self.assertEqual(render_diagrams.hit_path(paths["access"], gaps["access"]),
                         "M50 180 L111 180 M129 180 L210 180")
        paths["record"] = [(100, 180), (150, 180), (150, 280)]
        with self.assertRaisesRegex(ValueError, "shared line"):
            diagram_model.check_crossings(edges, paths, {})

    def test_edition_is_reproducible_and_cannot_be_overwritten(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            first = root / "first"
            receipt = build_example("reading-room", first)
            self.assertEqual(receipt, build_example("reading-room", root / "second"))
            for path, digest in receipt["files"].items():
                self.assertEqual(hashlib.sha256((first / path).read_bytes()).hexdigest(), digest)
                if path.endswith(".svg"):
                    ElementTree.parse(first / path)
            with self.assertRaisesRegex(ValueError, "already exists"):
                build_example("reading-room", first)
            self.assertEqual(json.loads((first / "manifest.json").read_text()), receipt)

    def test_missing_and_modified_official_art_are_rejected(self):
        _, sheets, _ = diagram_model.read_model(SKILL / "examples" / "weather-telemetry.json")
        with self.assertRaisesRegex(ValueError, "supply the reviewed local"):
            diagram_model.official_icons(sheets, None)
        registry = json.loads((SKILL / "assets" / "azure-v25.json").read_text())
        with tempfile.TemporaryDirectory() as temporary:
            archive = Path(temporary) / "not-official.zip"
            with zipfile.ZipFile(archive, "w") as file:
                file.writestr(registry["icons"]["application-insights"]["member"], b"<svg/>")
            with self.assertRaisesRegex(ValueError, "does not match the reviewed V25 bytes"):
                diagram_model.official_icons(sheets, archive)
