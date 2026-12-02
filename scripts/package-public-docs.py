"""Package the Meta Docs pages listed in the public navigation."""
import gzip
import hashlib
import io
import json
import re
import tarfile
from pathlib import Path
import sys

tag, commit, output = sys.argv[1:]
if not re.fullmatch(r"v\d+\.\d+\.\d+", tag) or not re.fullmatch(r"[a-f0-9]{40}", commit):
    raise SystemExit("Expected a release tag and source commit")

root = Path(__file__).resolve().parents[1] / "public-docs/meta"
navigation = json.loads((root / "meta.json").read_text())
members = {"meta.json": (root / "meta.json").read_bytes()}
for page in navigation["pages"]:
    if not re.fullmatch(r"[a-z0-9-]+", page):
        raise SystemExit(f"Invalid page: {page}")
    path = "index.md" if page == "index" else f"{page}/index.md"
    members[path] = (root / path).read_bytes()
members["manifest.json"] = json.dumps({
    "component": "meta",
    "version": tag[1:],
    "release_tag": tag,
    "source_commit": commit,
}, indent=2).encode() + b"\n"

destination = Path(output)
destination.mkdir(parents=True, exist_ok=True)
asset = destination / "ringfour-meta-docs.tar.gz"
with asset.open("wb") as stream, gzip.GzipFile(filename="", fileobj=stream, mode="wb", mtime=0) as compressed:
    with tarfile.open(fileobj=compressed, mode="w") as archive:
        for path, content in sorted(members.items()):
            entry = tarfile.TarInfo(f"ringfour-meta-docs/{path}")
            entry.size = len(content)
            archive.addfile(entry, io.BytesIO(content))
digest = hashlib.sha256(asset.read_bytes()).hexdigest()
(destination / "SHA256SUMS").write_text(f"{digest}  {asset.name}\n")
