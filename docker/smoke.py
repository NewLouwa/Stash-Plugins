"""Exercise the three plugin backends without accounts or external services."""
import hashlib
import json
from pathlib import Path
import runpy
import sys
import tempfile
import zipfile

from PIL import Image, ImageDraw, ImageFont
from mega import Mega

root = Path(sys.argv[1])
registry = json.loads((root / "plugins.json").read_bytes())


def load(key, filename):
    entry = registry[key]
    archive = root / entry["path"]
    assert hashlib.sha256(archive.read_bytes()).hexdigest() == entry["sha256"]
    dest = Path(tmp) / key
    with zipfile.ZipFile(archive) as package:
        package.extractall(dest)
    return runpy.run_path(str(dest / filename))


with tempfile.TemporaryDirectory() as tmp:
    mega = load("mega_import", "mega_import.py")
    assert mega["action_check"]({})["backend"] == "mega.py"
    assert isinstance(Mega(), Mega)
    print("MEGA client ready")
    detector = load("source_watermark_detector", "source_watermark_detector.py")
    image = Image.new("RGB", (410, 80), "white")
    ImageDraw.Draw(image).text((20, 10), "example.com", fill="black",
                               font=ImageFont.load_default(size=48))
    texts = detector["_ocr_region_text"](image)
    print("OCR", texts)
    assert any("example" in text for text in texts)
    checker = load("partial_dup_checker", "partialdup.py")
    fingerprint = checker["_phash_pil"]
    assert fingerprint(image) == fingerprint(image.copy())
    assert fingerprint(image) != fingerprint(Image.new("RGB", image.size))
    print("Duplicate comparison OK")
