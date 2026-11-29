"""Entry program for the 29 November 2026 news-image bounty.

Copies the finished front page (entry.png, drawn by draw.py at build
time) to the output directory. Standard library only, no network, and
the copy is byte for byte, so two runs write identical files.

Local run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import struct
import sys

MAX_BYTES = 1048576
MAX_PIXELS = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def gate_warnings(path):
    """Name each gate limit entry.png is past; empty when within them."""
    warnings = []
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        warnings.append(f"picture cap: entry.png is {size} bytes (max {MAX_BYTES})")
    with open(path, "rb") as fh:
        head = fh.read(24)
    if len(head) < 24 or head[:8] != PNG_SIGNATURE or head[12:16] != b"IHDR":
        warnings.append("picture: entry.png is not a PNG whose size can be read")
        return warnings
    width, height = struct.unpack(">II", head[16:24])
    if width > MAX_PIXELS or height > MAX_PIXELS:
        warnings.append(
            f"picture cap: entry.png is {width}x{height} pixels "
            f"(max {MAX_PIXELS}x{MAX_PIXELS})"
        )
    return warnings


def copy_bytes(source, target):
    with open(source, "rb") as src, open(target, "wb") as dst:
        while True:
            chunk = src.read(65536)
            if not chunk:
                break
            dst.write(chunk)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    copy_bytes(source, os.path.join(out_dir, "entry.png"))
    for warning in gate_warnings(source):
        print(f"main.py: {warning}", file=sys.stderr)


if __name__ == "__main__":
    main()
