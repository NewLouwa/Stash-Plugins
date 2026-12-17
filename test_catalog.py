import tempfile
import unittest
import zipfile
from pathlib import Path
import catalog


class Tests(unittest.TestCase):
    def test_index(self):
        registry = catalog.json.loads(catalog.REGISTRY.read_text())
        self.assertEqual(catalog.render(registry), catalog.INDEX.read_bytes())
        entry = next(iter(registry.values()))
        entry["sha256"] = "0" * 64
        with self.assertRaises(ValueError):
            catalog.render(registry)

    def test_import(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "demo.zip"
            with zipfile.ZipFile(path,"w") as z:
                z.writestr("demo.yml", "name: Demo\nversion: 1.0.0\n")
                z.writestr("ui/main.js", "void 0")
            self.assertEqual(catalog.inspect(path)["path"], "packages/demo-1.0.0.zip")

    def test_unsafe_names(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.zip"
            for name in ["../escape", "/absolute", "C:/path", "DEMO.YML", "x/../../y", "other.yml"]:
                with self.subTest(name=name):
                    with zipfile.ZipFile(path,"w") as z:
                        z.writestr("demo.yml", "name: Demo\nversion: 1.0.0\n")
                        z.writestr(name,"x")
                    with self.assertRaises(ValueError):
                        catalog.inspect(path)
