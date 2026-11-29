"""Copy the pre-rendered front page for 29 November 2026 to the output dir.

The image itself (entry.png, next to this file) was rendered at build time
by render_news.py from the day's news. This program only copies those bytes
to MAKEFUN_OUTPUT_DIR (or /output), so the grader sees exactly the image
the entry was built with. Standard library only: the image grader's
python:3.13 image has no Pillow, so nothing here may import it at top level.
"""

import hashlib
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, dest)
    size = os.path.getsize(dest)
    digest = hashlib.sha256(open(dest, "rb").read()).hexdigest()
    print(f"wrote {dest} ({size} bytes, sha256 {digest})")
    # Optional sanity check: read the PNG header with the stdlib only.
    # A Pillow probe is allowed too, but only inside try/except ImportError
    # so the program still exits 0 on a grader image without Pillow.
    try:
        from PIL import Image  # type: ignore

        with Image.open(dest) as im:
            print(f"image format {im.format}, size {im.size}")
    except ImportError:
        with open(dest, "rb") as fh:
            header = fh.read(33)
        if header[:8] == b"\x89PNG\r\n\x1a\n" and len(header) >= 24:
            width = int.from_bytes(header[16:20], "big")
            height = int.from_bytes(header[20:24], "big")
            print(f"image format PNG, size ({width}, {height})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
