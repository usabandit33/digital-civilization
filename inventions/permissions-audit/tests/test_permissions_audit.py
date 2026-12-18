import importlib.util
import os
import tempfile
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "permissions_audit.py"
SPEC = importlib.util.spec_from_file_location("permissions_audit", MODULE_PATH)
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)

class PermissionsAuditTests(unittest.TestCase):
    def test_clean_tree(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); (root / "file.txt").write_text("ok", encoding="utf-8")
            result = module.audit(root, excludes=())
            self.assertTrue(result["ok"]); self.assertGreaterEqual(result["scanned"], 2)

    def test_world_writable_file_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); target = root / "file.txt"; target.write_text("x", encoding="utf-8")
            os.chmod(target, 0o666)
            result = module.audit(root, excludes=())
            self.assertFalse(result["ok"])
            self.assertEqual(result["findings"][0]["mode_octal"], "0666")
            self.assertIn("world_writable", result["findings"][0]["flags"])

    def test_setgid_directory_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); target = root / "dir"; target.mkdir(); os.chmod(target, 0o2775)
            result = module.audit(root, excludes=())
            flagged = next(item for item in result["findings"] if item["path"] == "dir")
            self.assertIn("group_writable", flagged["flags"]); self.assertIn("setgid", flagged["flags"])

    def test_excludes_and_symlinks(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); ignored = root / ".git"; ignored.mkdir(); (ignored / "secret").write_text("x")
            target = root / "real.txt"; target.write_text("x")
            link = root / "link"
            try: link.symlink_to(target)
            except (OSError, NotImplementedError): self.skipTest("symlinks unavailable")
            result = module.audit(root)
            paths = {item["path"] for item in result["findings"]}
            self.assertNotIn(".git/secret", paths); self.assertNotIn("link", paths)

    def test_max_depth(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); nested = root / "a" / "b"; nested.mkdir(parents=True); (nested / "file").write_text("x")
            result = module.audit(root, max_depth=1, excludes=())
            self.assertNotIn("a/b/file", {item["path"] for item in result["findings"]})

if __name__ == "__main__":
    unittest.main()
