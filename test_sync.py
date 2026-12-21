import io
import unittest
import zipfile
import sync


class SyncTests(unittest.TestCase):
    def test_order(self):
        versions = ["0.9.9", "0.10.0-beta.2", "0.10.0-beta.10", "0.10.0", "0.11.0"]
        self.assertEqual(sorted(reversed(versions), key=sync.order), versions)

    def test_refuse_downgrade_and_changed_archive(self):
        entries = {"demo": dict(version="1.0.0", date="2026-01-01 01:00:00", sha256="0"*64)}
        data = io.BytesIO()
        with zipfile.ZipFile(data, "w") as z:
            z.writestr("demo.yml", "name: Demo\nversion: 1.0.0\n")
        for version in ("0.9.0", "1.0.0", "2.0.0"):
            with self.assertRaises(ValueError):
                sync.stage(entries, "demo", version, "2026-01-01 00:00:00", data.getvalue())
        with self.assertRaises(ValueError):
            sync.stage({}, "other", "1.0.0", "2026-01-01 00:00:00", data.getvalue())
