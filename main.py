#!/usr/bin/env python3
"""Runner for the news-image-20261129 entry (Sunday 29 November 2026).

v2: Spain results poster (PP 133, PSOE 115, VOX 52; right bloc 187
past 176; Sanchez concedes), 37 dated stories from 29 countries.

Reads the poster ``image.png`` shipped next to this file, checks it
against the bounty gate (whole PNG, 1024x1024, at most 1 MiB), and
writes it byte-for-byte to ``entry.png`` inside the output directory
(``$MAKEFUN_OUTPUT_DIR``, or ``/output`` when unset).

The poster is drawn by ``draw_poster.py`` in this same directory; this
runner never redraws or alters it, so the two grader runs produce
identical bytes. Standard library only, Python 3.13.
"""

import hashlib
import os
import struct
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
SIZE_LIMIT = 1024 * 1024
SIDE = 1024


def die(message):
    print("error: " + message, file=sys.stderr)
    sys.exit(1)


def check_poster(data):
    if len(data) < 33:
        die("image.png too short to be a PNG (%d bytes)" % len(data))
    if data[:8] != PNG_MAGIC:
        die("image.png is not a PNG (bad magic bytes)")
    if data[12:16] != b"IHDR":
        die("image.png has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if width != SIDE or height != SIDE:
        die("image.png is %dx%d, expected %dx%d"
            % (width, height, SIDE, SIDE))
    if len(data) > SIZE_LIMIT:
        die("image.png is %d bytes, over the 1 MiB cap" % len(data))
    return width, height


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def main():
    here = Path(__file__).resolve().parent
    source = here / "image.png"
    if not source.is_file():
        die("image.png missing next to main.py")

    try:
        data = source.read_bytes()
    except OSError as exc:
        die("cannot read image.png: %s" % exc)

    check_poster(data)

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.png"
        target.write_bytes(data)
        written = target.read_bytes()
    except OSError as exc:
        die("cannot write entry.png: %s" % exc)

    if written != data:
        die("entry.png differs from image.png after write")
    print("wrote %s (%d bytes, sha256 %s)"
          % (target, len(data), sha256(data)))


if __name__ == "__main__":
    main()
