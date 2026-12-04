#!/usr/bin/env python3
"""Trim black letterboxing and social-app framing from selected BAFO gallery photos.

Only the black margins at the top and bottom are removed. Photo content is not
retouched, reconstructed, or AI-generated.
"""
from pathlib import Path
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]
PHOTOS = ROOT / "assets" / "photos"
FILES = [
    "2026-11-17-bafo-event-speaker-screenshot.jpg",
    "2026-11-17-bafo-social-video-screenshot.jpg",
    "2026-11-17-community-meal-service.jpg",
    "2026-11-17-housing-advocacy-demonstration-group.jpg",
    "2026-11-17-housing-advocacy-placards.jpg",
    "2026-11-10-bafo-member-portrait-outdoors.jpg",
]

def dark_fraction_in_centre(image: Image.Image, y: int) -> float:
    """Measure the proportion of dark pixels across the central 60% of a row."""
    width, _ = image.size
    left = int(width * 0.20)
    right = max(left + 1, int(width * 0.80))
    step = max(1, (right - left) // 500)
    xs = range(left, right, step)
    dark = total = 0
    for x in xs:
        r, g, b = image.getpixel((x, y))[:3]
        total += 1
        if max(r, g, b) <= 38:
            dark += 1
    return dark / max(total, 1)

def find_edge_bar(image: Image.Image, from_top: bool) -> int:
    """Return the first image row after a contiguous black margin."""
    width, height = image.size
    limit = int(height * 0.42)
    positions = range(0, limit) if from_top else range(height - 1, height - limit - 1, -1)
    boundary = 0
    for y in positions:
        if dark_fraction_in_centre(image, y) >= 0.72:
            boundary += 1
        else:
            break
    return boundary

def main() -> None:
    for filename in FILES:
        path = PHOTOS / filename
        if not path.is_file():
            raise FileNotFoundError(path)

        with Image.open(path) as source:
            image = ImageOps.exif_transpose(source).convert("RGB")
            width, height = image.size
            top = find_edge_bar(image, from_top=True)
            bottom = find_edge_bar(image, from_top=False)
            new_height = height - top - bottom

            if top + bottom < 16:
                print(f"SKIP {filename}: no substantial black margins detected ({width}x{height})")
                continue
            if new_height < int(height * 0.50):
                raise ValueError(
                    f"Safety stop for {filename}: crop would remove too much "
                    f"({top}px top, {bottom}px bottom from {height}px)"
                )

            cropped = image.crop((0, top, width, height - bottom))
            icc = source.info.get("icc_profile")
            cropped.save(
                path,
                format="JPEG",
                quality=95,
                optimize=True,
                progressive=True,
                icc_profile=icc,
            )
            print(
                f"TRIM {filename}: {width}x{height} -> {cropped.width}x{cropped.height} "
                f"(top {top}px, bottom {bottom}px)"
            )

if __name__ == "__main__":
    main()
