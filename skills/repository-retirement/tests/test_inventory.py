import importlib.util
import json
import os
from pathlib import Path
import stat
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch


SOURCE = Path(__file__).resolve().parents[1] / "scripts" / "inventory.py"
SPEC = importlib.util.spec_from_file_location("retirement_inventory", SOURCE)
inventory = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(inventory)


class InventoryTests(unittest.TestCase):
    def test_all_entries_without_body_reads_or_automatic_clearance(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "repo"
            root.mkdir()
            (root / ".git").mkdir()
            (root / "empty").mkdir()
            (root / ".gitignore").write_text("ignored/\n", encoding="utf-8")
            (root / "ignored").mkdir()
            (root / "ignored" / "original.txt").write_text("fictional", encoding="utf-8")
            (root / ".env").write_text("fixture, not a credential", encoding="utf-8")
            with patch.object(Path, "open", side_effect=AssertionError("No body reads")):
                report = inventory.scan(root)
            observed = {row["path"] for row in report["entries"]}
            self.assertEqual(observed, {
                ".", ".git", "empty", ".gitignore", "ignored",
                str(Path("ignored") / "original.txt"), ".env",
            })
            self.assertTrue(report["enumerationComplete"])
            self.assertFalse(report["contentReviewed"])
            self.assertFalse(report["deletionAuthorized"])
            self.assertEqual({row["classification"] for row in report["entries"]}, {"unreviewed"})

    def test_enumeration_error_is_explicit_and_partial(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            with patch.object(inventory.os, "scandir", side_effect=PermissionError(13, "fixture denial")):
                report = inventory.scan(root)
            self.assertFalse(report["enumerationComplete"])
            self.assertEqual(report["errors"], [{"path": ".", "operation": "enumerate", "errno": 13}])

    def test_reparse_attribute_and_symlink_are_boundaries(self):
        self.assertTrue(inventory.is_boundary(SimpleNamespace(
            st_mode=stat.S_IFDIR, st_file_attributes=0x400)))
        self.assertTrue(inventory.is_boundary(SimpleNamespace(st_mode=stat.S_IFLNK)))
        self.assertFalse(inventory.is_boundary(SimpleNamespace(st_mode=stat.S_IFREG)))

    def test_output_is_new_and_outside_source(self):
        with tempfile.TemporaryDirectory() as temporary:
            parent = Path(temporary)
            root = parent / "repo"
            root.mkdir()
            report = inventory.scan(root)
            with self.assertRaises(ValueError):
                inventory.write_report(root, root / "report.json", report)
            output = parent / "private.json"
            inventory.write_report(root, output, report)
            self.assertEqual(json.loads(output.read_text(encoding="utf-8")), report)
            with self.assertRaises(FileExistsError):
                inventory.write_report(root, output, report)

    def test_links_are_reported_not_followed_and_linked_roots_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            parent = Path(temporary)
            root = parent / "repo"
            root.mkdir()
            external = parent / "external"
            external.mkdir()
            (external / "unique.txt").write_text("fictional original", encoding="utf-8")
            link = root / "linked"
            try:
                os.symlink(external, link, target_is_directory=True)
            except OSError as exc:
                self.skipTest(f"Account cannot create symlinks: errno {exc.errno}")
            report = inventory.scan(root)
            self.assertEqual(report["boundaries"], ["linked"])
            self.assertNotIn(str(Path("linked") / "unique.txt"), [row["path"] for row in report["entries"]])
            with self.assertRaises(ValueError):
                inventory.scan(link)
            (external / "child").mkdir()
            with self.assertRaises(ValueError):
                inventory.scan(link / "child")
            with self.assertRaises(ValueError):
                inventory.write_report(root, link / "private.json", report)


if __name__ == "__main__":
    unittest.main()
