#!/usr/bin/env python3
"""Convert a .webp image to .png, resizing to ~1000px wide if larger."""
import sys
from pathlib import Path
from PIL import Image

TARGET_WIDTH = 1000


def convert(src_path: str) -> Path:
    src = Path(src_path)
    img = Image.open(src)

    if img.width > TARGET_WIDTH:
        ratio = TARGET_WIDTH / img.width
        new_size = (TARGET_WIDTH, round(img.height * ratio))
        img = img.resize(new_size, Image.LANCZOS)

    dest = src.with_suffix(".png")
    img.convert("RGBA").save(dest, "PNG")
    return dest


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(f"Usage: {sys.argv[0]} <image.webp>")

    dest = convert(sys.argv[1])
    print(f"Saved {dest}")
