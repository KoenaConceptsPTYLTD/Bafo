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
    """Find a sustained transition from black letterboxing into the photo.

    A short non-black interruption (such as a thin white capture line) inside
    the black margin is ignored; several consecutive content rows are required.
    """
    _, height = image.size
    limit = int(height * 0.42)
    window = 8
    min_content_rows = 5
    if from_top:
        positions = range(0, max(0, limit - window + 1))
        row_at = lambda i: i
    else:
        positions = range(height - 1, height - limit + window - 2, -1)
        row_at = lambda i: i
    flags = {
        y: dark_fraction_in_centre(image, y) < 0.72
        for y in range(height - limit - 1, height) if not from_top
    } if not from_top else {
        y: dark_fraction_in_centre(image, y) < 0.72
        for y in range(0, limit)
    }

    for edge_index in positions:
        ys = [edge_index + j for j in range(window)] if from_top else [edge_index - j for j in range(window)]
        if sum(flags.get(y, False) for y in ys) >= min_content_rows:
            # Return the first sustained photo row rather than a stray bright line.
            for y in ys:
                if flags.get(y, False):
                    return y if from_top else height - 1 - y
    return 0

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
