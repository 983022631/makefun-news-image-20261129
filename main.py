"""Ship the 29 November 2026 front page to the grader output folder.

The PNG beside this file was rendered ahead of time by draw.py. This
program performs one job only: place those exact bytes at
entry.png inside MAKEFUN_OUTPUT_DIR, or /output in the sandbox. It
then reports, without altering the copy, any gate limit the picture
exceeds. Nothing here touches the network.

Try it locally with:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import struct
import sys

BYTE_CEILING = 1048576
EDGE_CEILING = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def limit_notes(picture_path):
    notes = []
    total = os.path.getsize(picture_path)
    if total > BYTE_CEILING:
        notes.append(f"picture cap: entry.png is {total} bytes (max {BYTE_CEILING})")
    with open(picture_path, "rb") as handle:
        opening = handle.read(24)
    readable = len(opening) == 24 and opening[:8] == PNG_MAGIC and opening[12:16] == b"IHDR"
    if not readable:
        notes.append("picture: entry.png is not a PNG whose size can be read")
        return notes
    across, down = struct.unpack(">II", opening[16:24])
    if across > EDGE_CEILING or down > EDGE_CEILING:
        notes.append(f"picture cap: entry.png is {across}x{down} pixels (max {EDGE_CEILING}x{EDGE_CEILING})")
    return notes


def transfer(origin, destination):
    with open(origin, "rb") as incoming, open(destination, "wb") as outgoing:
        for block in iter(lambda: incoming.read(65536), b""):
            outgoing.write(block)


def run():
    folder = os.path.dirname(os.path.abspath(__file__))
    picture = os.path.join(folder, "entry.png")
    target_folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target_folder, exist_ok=True)
    transfer(picture, os.path.join(target_folder, "entry.png"))
    for note in limit_notes(picture):
        print(f"main.py: {note}", file=sys.stderr)


if __name__ == "__main__":
    run()
