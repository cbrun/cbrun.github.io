#!/usr/bin/env python3
"""Materialize the archived Capella illustrations without contacting the Wayback Machine."""
import argparse
import hashlib
from html.parser import HTMLParser
from pathlib import Path, PurePosixPath
import shutil
import tarfile
import tempfile
from urllib.parse import unquote, urlsplit

PACK = Path(__file__).resolve().parent
PREFIX = "/capella/toycatapult-tutorial/"
IMAGE_PREFIX = PREFIX + "archive-assets/"
IMAGE_COUNT = 344
ZIP_SHA256 = "5e7c57cc62da6be1f8de362f6fc76e45488b5e6ba1542617dd2473fba1b328a0"
FIGURE_SHA256 = "535394e115453eb6b0ce07663cdd1d9c9a4011b1995503c3cdf472de937cf139"
CHAPTERS = ("index.html", "01-getting-started.html", "02-operational-analysis.html",
            "03-system-analysis.html", "04-logical-architecture.html",
            "05-physical-architecture.html", "06-document-generation.html",
            "07-class-diagrams.html", "08-case-studies.html")


class Figures(HTMLParser):
    def __init__(self):
        super().__init__()
        self.paths = []

    def handle_starttag(self, tag, attrs):
        if tag == "img":
            path = unquote(urlsplit(dict(attrs).get("src", "")).path)
            if path.startswith(IMAGE_PREFIX):
                self.paths.append(path.removeprefix(IMAGE_PREFIX))


def restore(out):
    parts = sorted(PACK.glob("part-[0-9][0-9][0-9]"))
    if [p.name for p in parts] != [f"part-{i:03d}" for i in range(21)]:
        raise SystemExit("ToyCatapult archive parts are incomplete")
    out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryFile() as joined:
        digest = hashlib.sha256()
        for part in parts:
            with part.open("rb") as src:
                for data in iter(lambda: src.read(65536), b""):
                    digest.update(data)
                    joined.write(data)
        if digest.hexdigest() != FIGURE_SHA256:
            raise SystemExit("The joined figure archive failed SHA-256 verification")
        joined.seek(0)
        with tarfile.open(fileobj=joined, mode="r:gz") as archive:
            members = []
            seen = set()
            for item in archive.getmembers():
                path = PurePosixPath(item.name)
                if item.isdir():
                    continue
                if (not item.isfile() or path.is_absolute() or ".." in path.parts
                        or len(path.parts) != 2 or not path.parts[0].startswith("Img")
                        or path.suffix not in (".png", ".jpg", ".gif", ".webp")
                        or path in seen):
                    raise SystemExit(f"Unexpected figure archive entry: {item.name}")
                seen.add(path)
                members.append((item, path))
            if len(members) != IMAGE_COUNT:
                raise SystemExit(f"Expected {IMAGE_COUNT} distinct figures; found {len(members)}")
            for item, path in members:
                src = archive.extractfile(item)
                target = out.joinpath(*path.parts)
                target.parent.mkdir(parents=True, exist_ok=True)
                with src, target.open("wb") as fd:
                    shutil.copyfileobj(src, fd)


def check(chapters_dir):
    seen = []
    for chapter in CHAPTERS:
        check = Figures()
        check.feed((chapters_dir / chapter).read_text(encoding="utf-8"))
        seen.extend(check.paths)
    if len(seen) != 347 or len(set(seen)) != IMAGE_COUNT:
        raise SystemExit(f"Rendered tutorial has {len(seen)} figure placements and {len(set(seen))} distinct files")
    assets = chapters_dir / "archive-assets"
    for image in seen:
        if not (assets / image).is_file():
            raise SystemExit(f"Rendered tutorial points to a missing figure: {image}")
    archive = assets / "Downloads" / "ToyCatapultExport.zip"
    if hashlib.sha256(archive.read_bytes()).hexdigest() != ZIP_SHA256:
        raise SystemExit("Rendered site does not contain the original verified Capella project ZIP")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path, help="directory where the restored figures should be written")
    parser.add_argument("--check-site", action="store_true", help="verify the rendered chapters and ZIP beside the output directory")
    args = parser.parse_args()
    restore(args.out)
    if args.check_site:
        check(args.out.parent)
