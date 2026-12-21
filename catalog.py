"""Validate and assemble a Stash source from independent plugin archives."""
import argparse
import datetime
import hashlib
import json
from pathlib import Path
import re
import stat
import zipfile
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ROOT = Path(__file__).resolve().parent
REGISTRY = ROOT / "plugins.json"
INDEX = ROOT / "index.yml"
ID = r"[A-Za-z0-9][A-Za-z0-9_-]*"
VERSION = r"\d+\.\d+\.\d+(?:-[a-zA-Z0-9.-]+)?"


def inspect(path):
    with zipfile.ZipFile(path) as z:
        names = set()
        for item in z.infolist():
            name = item.filename.rstrip("/")
            if (not name or "\\" in name or ":" in name or name.casefold() in names
                    or any(p in ("", ".", "..") for p in name.split("/"))
                    or stat.S_ISLNK(item.external_attr >> 16)):
                raise ValueError("Unsafe or duplicate archive entry")
            names.add(name.casefold())
        if sum(x.file_size for x in z.infolist()) > 70_000_000 or z.testzip():
            raise ValueError("Oversized or invalid archive")
        manifests = [n for n in z.namelist() if re.fullmatch(r"(?:MoviesToolkit/MoviesToolkit|" + ID + r")\.yml", n)]
        if len(manifests) != 1:
            raise ValueError("Expected one root plugin manifest")
        manifest = manifests[0]
        text = z.read(manifest).decode("utf-8")
        def field(key):
            matches = re.findall(r"^" + key + r":[ \t]+([^\r\n]+)", text, re.M)
            if len(matches) != 1:
                raise ValueError("Expected one " + key)
            return matches[0].strip().strip("'\"")
        plugin = Path(manifest).stem
        version = field("version")
        if not re.fullmatch(VERSION, version):
            raise ValueError("Invalid version")
        # Legacy source branches version their builds with a UTC timestamp.
        return dict(id=plugin, name=field("name"), version=version,
                    path=f"packages/{plugin}-{version}.zip",
                    sha256=hashlib.sha256(path.read_bytes()).hexdigest())


def render(entries):
    lines = []
    for key, entry in sorted(entries.items()):
        if not re.fullmatch(ID, key) or entry["id"] != key or not re.fullmatch(VERSION,entry["version"]):
            raise ValueError("Invalid plugin ID or version")
        if entry["path"] != f"packages/{key}-{entry['version']}.zip":
            raise ValueError("Invalid package path")
        path = ROOT / entry["path"]
        if path.is_symlink() or path.resolve().parent != ROOT / "packages":
            raise ValueError("Package must be a local file")
        data = inspect(path)
        if key in ("partial_dup_checker", "source_watermark_detector") and re.fullmatch(
                re.escape(data["version"]) + r"-\d{8}-\d{6}", entry["version"]):
            data["version"] = entry["version"]
            data["path"] = entry["path"]
        if entry != dict(data, date=entry["date"]):
            raise ValueError("Package hash or metadata mismatch")
        datetime.datetime.strptime(entry["date"], "%Y-%m-%d %H:%M:%S")
        for field in ("id", "name", "version", "date", "path", "sha256"):
            lines.append(("- " if field == "id" else "  ") + field + ": " + json.dumps(entry[field], ensure_ascii=False))
    return ("\n".join(lines) + "\n").encode("utf-8")


def serve(entries, index, port):
    files = {"/index.yml": index}
    for entry in entries.values():
        files["/" + entry["path"]] = (ROOT / entry["path"]).read_bytes()

    class Source(BaseHTTPRequestHandler):
        def do_GET(self):
            data = files.get(self.path)
            if data is None:
                self.send_error(404)
                return
            self.send_response(200)
            self.send_header("Content-Type", "application/zip" if self.path.endswith(".zip") else "application/yaml")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

    with ThreadingHTTPServer(("127.0.0.1", port), Source) as server:
        print(f"http://127.0.0.1:{port}/index.yml", flush=True)
        server.serve_forever()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["add","check","build","serve"])
    parser.add_argument("--port", type=int, default=18081)
    parser.add_argument("archive", type=Path, nargs="?")
    parser.add_argument("--date", help="UTC date, YYYY-MM-DD HH:MM:SS")
    args = parser.parse_args()
    entries = json.loads(REGISTRY.read_text(encoding="utf-8"))
    if args.action == "add":
        if not args.archive or not args.date:
            parser.error("add requires an archive and --date")
        datetime.datetime.strptime(args.date, "%Y-%m-%d %H:%M:%S")
        entry = inspect(args.archive)
        dest = ROOT / entry["path"]
        dest.parent.mkdir(exist_ok=True)
        if dest.is_symlink() or dest.parent.resolve() != ROOT / "packages":
            raise ValueError("Invalid package path")
        if dest.exists() and dest.read_bytes() != args.archive.read_bytes():
            raise ValueError("A version cannot be overwritten. Bump the version first.")
        if not dest.exists():
            dest.write_bytes(args.archive.read_bytes())
        entries[entry["id"]] = dict(entry, date=args.date)
    result = render(entries)
    if args.action in ("check", "serve"):
        if INDEX.read_bytes() != result:
            raise ValueError("Regenerate index.yml")
        if args.action == "serve":
            serve(entries, result, args.port)
    else:
        REGISTRY.write_bytes((json.dumps(entries, indent=2, sort_keys=True) + "\n").encode())
        INDEX.write_bytes(result)
    print(f"{len(entries)} plugin(s) verified")


if __name__ == "__main__":
    main()
