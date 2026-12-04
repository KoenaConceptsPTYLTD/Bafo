#!/usr/bin/env python3
"""Validate the BAFO static website before GitHub Pages deployment."""
from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse
import sys

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "index.html"
ASSETS = ROOT / "assets"


class SiteParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: set[str] = set()
        self.references: list[tuple[str, str]] = []
        self.images: list[tuple[str, str | None]] = []
        self.errors: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = dict(attrs)
        element_id = data.get("id")
        if element_id:
            if element_id in self.ids:
                self.errors.append(f"Duplicate id: {element_id}")
            self.ids.add(element_id)

        for attr in ("src", "href"):
            value = data.get(attr)
            if value:
                self.references.append((tag, value))
                if tag == "img" and attr == "src":
                    self.images.append((value, data.get("alt")))


def main() -> int:
    if not INDEX.is_file():
        print("ERROR: index.html is missing", file=sys.stderr)
        return 1
    if not ASSETS.is_dir():
        print("ERROR: assets/ directory is missing", file=sys.stderr)
        return 1

    parser = SiteParser()
    parser.feed(INDEX.read_text(encoding="utf-8"))
    parser.close()
    errors = list(parser.errors)

    for tag, ref in parser.references:
        parsed = urlparse(ref)
        if ref.startswith("#"):
            anchor = ref[1:]
            if anchor and anchor not in parser.ids:
                errors.append(f"Missing internal anchor target: {ref}")
            continue
        if parsed.scheme or ref.startswith("//") or ref.startswith("data:"):
            continue
        if tag == "a" and not parsed.path:
            continue
        path = (ROOT / parsed.path).resolve()
        if not path.exists():
            errors.append(f"Missing local reference on <{tag}>: {ref}")

    supported_image_types = {".png", ".jpg", ".jpeg", ".webp"}
    for src, alt in parser.images:
        if Path(urlparse(src).path).suffix.lower() not in supported_image_types:
            errors.append(f"Unsupported image format: {src}")
        if alt is None:
            errors.append(f"Image is missing its alt attribute: {src}")

    image_assets = sorted(
        p for p in ASSETS.rglob("*")
        if p.is_file() and p.suffix.lower() in supported_image_types
    )
    if not image_assets:
        errors.append("No supported image assets found in assets/")
    if list(ASSETS.rglob("*.svg")):
        errors.append("SVG assets remain in assets/")

    if errors:
        print("Website validation failed:")
        for error in errors:
            print(f" - {error}")
        return 1

    print("BAFO website validation passed.")
    print(f" - HTML parsed successfully ({len(parser.ids)} unique IDs)")
    print(f" - Local references checked ({len(parser.references)})")
    print(f" - Website images checked ({len(parser.images)})")
    print(f" - Supported image assets available ({len(image_assets)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
