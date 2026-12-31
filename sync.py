"""Mirror published NewLouwa plugins. Never run downloaded code."""
import hashlib
import io
import json
import re
import tempfile
import urllib.request
import zipfile
from pathlib import Path

import catalog

INDEXES = {
    "reencode": "StashReencode/main",
    "stash-ember": "StashEmber/main",
    "MoviesToolkit": "stash-movies-toolkit/main",
    "partial_dup_checker": "PartialDupChecker/source",
    "source_watermark_detector": "SourceWatermarkDetector/source",
    "photo_review": "StashPhotoReview/source",
    "StashHideDonate": "StashHideDonate/main",
    "stash_custom_links": "StashCustomLinks/main/dist",
}
RELEASES = {"discovery": "StashDiscovery", "BetterTag": "BetterTag", "stash-audio": "StashAudio", "giffy": "Giffy",
            "performer-duplicates": "StashPerformerDuplicates"}
RAW = "https://raw.githubusercontent.com/NewLouwa/"
API = "https://api.github.com/repos/NewLouwa/"


def get(url, limit=1_000_000):
    with urllib.request.urlopen(url, timeout=90) as r:
        data = r.read(limit + 1)
    if len(data) > limit:
        raise ValueError("Download too large")
    return data


def order(version):
    if not re.fullmatch(catalog.VERSION, version):
        raise ValueError("Bad version")
    base, _, suffix = version.partition("-")
    parts = tuple((0, int(x)) if x.isdigit() else (1, x) for x in suffix.split("."))
    return tuple(map(int, base.split("."))), not suffix, parts


def remote(key):
    import yaml
    if key in INDEXES:
        base = RAW + INDEXES[key] + "/"
        rows = yaml.safe_load(get(base + "index.yml"))
        entry, = [e for e in rows if e["id"] == key]
        path = entry["path"]
        if not re.fullmatch(r"(?:[a-zA-Z0-9_-]+/)*[\w.-]+\.zip", path):
            raise ValueError("Unexpected archive path")
        if entry.get("requires"):
            raise ValueError("Review new dependencies")
        return entry["version"], str(entry["date"]), base + path, entry["sha256"]
    repo = RELEASES[key]
    releases = json.loads(get(API + repo + "/releases?per_page=20", 5_000_000))
    release = max((x for x in releases if not x["draft"] and
                   (not x["prerelease"] or key == "giffy") and
                   re.fullmatch("v" + catalog.VERSION, x["tag_name"])),
                  key=lambda x: order(x["tag_name"][1:]))
    asset, = [a for a in release["assets"] if a["name"].endswith(".zip")]
    url = asset["browser_download_url"]
    if not url.startswith("https://github.com/NewLouwa/" + repo + "/releases/download/"):
        raise ValueError("Unexpected asset")
    return (release["tag_name"][1:], release["published_at"][:19].replace("T", " "),
            url, asset["digest"].removeprefix("sha256:"))


def mega():
    import yaml
    # No release assets in this repository. Pin all four runtime files to one commit.
    tip = json.loads(get(API + "Mega_Import_Plugin/commits/main", 8_000_000))
    prefix = RAW + "Mega_Import_Plugin/" + tip["sha"] + "/"
    data = io.BytesIO()
    with zipfile.ZipFile(data, "w") as z:
        for ext in ("yml", "py", "js", "css"):
            name = "mega_import." + ext
            body = get(prefix + name, 5_000_000)
            if ext == "yml":
                version = yaml.safe_load(body)["version"]
            info = zipfile.ZipInfo(name)
            info.create_system = 0  # Reproduce the first archive on Linux and Windows.
            info.external_attr = 0o600 << 16
            z.writestr(info, body)
    return version, tip["commit"]["committer"]["date"][:19].replace("T", " "), data.getvalue()


def stage(entries, key, version, date, data):
    old = entries.get(key)
    if old and (order(version) < order(old["version"]) or
                (version != old["version"] and date <= old["date"])):
        raise ValueError("Refusing older version or non-increasing date")
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "package.zip"
        path.write_bytes(data)
        entry = catalog.inspect(path)
    if key in ("partial_dup_checker", "source_watermark_detector") and re.fullmatch(
            re.escape(entry["version"]) + r"-\d{8}-\d{6}", version):
        entry["version"] = version
        entry["path"] = f"packages/{key}-{version}.zip"
    if entry["id"] != key or entry["version"] != version:
        raise ValueError("Package identity mismatch")
    if old and version == old["version"]:
        if entry["sha256"] != old["sha256"]:
            raise ValueError("Changed bytes for published version")
        return
    dest = catalog.ROOT / entry["path"]
    if dest.is_symlink() or (dest.exists() and dest.read_bytes() != data):
        raise ValueError("Immutable archive")
    if not dest.exists():
        dest.write_bytes(data)
    entries[key] = dict(entry, date=date)
    print("Added", key, version)


def main():
    entries = json.loads(catalog.REGISTRY.read_bytes())
    for key in [*INDEXES, *RELEASES]:
        print("Checking", key, flush=True)
        version, date, url, digest = remote(key)
        old = entries.get(key, {})
        if old.get("version") == version and old.get("sha256") == digest:
            continue
        data = get(url, 48_000_000)
        if hashlib.sha256(data).hexdigest() != digest:
            raise ValueError("Bad digest for " + key)
        stage(entries, key, version, date, data)
    stage(entries, "mega_import", *mega())
    index = catalog.render(entries)
    catalog.REGISTRY.write_bytes((json.dumps(entries, indent=2, sort_keys=True) + "\n").encode())
    catalog.INDEX.write_bytes(index)


if __name__ == "__main__":
    main()
