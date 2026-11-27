#!/usr/bin/env python3
"""Convert theme artwork (PNG/JPG) to WebP next to the original, then delete the original.

    pip install pillow
    python tools/to_webp.py static/spirit/pages/page-new.png [more files...]

UI images (anything under static/spirit/ui/) are scaled down to 768 px wide,
because challenge cards never show them bigger than that.
"""
import sys
from pathlib import Path

from PIL import Image

QUALITY = 82


def convert(path: Path) -> None:
    im = Image.open(path)
    im.load()
    if "ui" in path.parts and im.width > 768:
        im = im.resize((768, round(im.height * 768 / im.width)), Image.LANCZOS)
    out = path.with_suffix(".webp")
    im.save(out, "WEBP", quality=QUALITY, method=6)
    print(f"{path} ({path.stat().st_size // 1024} KB) -> {out.name} ({out.stat().st_size // 1024} KB)")
    path.unlink()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for arg in sys.argv[1:]:
        convert(Path(arg))
