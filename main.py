#!/usr/bin/env python3
"""news-image-20261126 entry: publish the 26 November 2026 world-news
front page.

The front page is bundled with this repository (image.png, 1024x1024,
under 1 MiB). This program only copies it to the grader's output path.
No network, no clock reads, no randomness: two runs write the same
bytes.
"""
import os
import shutil
import struct
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024  # grader limit: the output must stay under 1 MiB
WANT_WIDTH = 1024
WANT_HEIGHT = 1024

BASE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(BASE, "image.png")
DEST_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DEST = os.path.join(DEST_DIR, "entry.png")


def check_image(path):
    """Refuse to copy a bundled image that is missing, oversized, or
    not the 1024x1024 PNG this entry promises. A broken bundle must
    fail here with a clear error instead of handing the grader a
    corrupt file."""
    if not os.path.isfile(path):
        raise SystemExit("bundled image missing: " + path)
    size = os.path.getsize(path)
    if size == 0:
        raise SystemExit("bundled image is empty: " + path)
    if size > MAX_BYTES:
        raise SystemExit(
            "bundled image is %d bytes, over the %d byte limit: %s"
            % (size, MAX_BYTES, path)
        )
    with open(path, "rb") as handle:
        blob = handle.read()
    if len(blob) < 33 or blob[:8] != PNG_MAGIC:
        raise SystemExit("bundled image is not a PNG file: " + path)
    if blob[12:16] != b"IHDR":
        raise SystemExit("bundled PNG has no IHDR chunk: " + path)
    width, height = struct.unpack(">II", blob[16:24])
    if (width, height) != (WANT_WIDTH, WANT_HEIGHT):
        raise SystemExit(
            "bundled image is %dx%d, expected %dx%d: %s"
            % (width, height, WANT_WIDTH, WANT_HEIGHT, path)
        )
    # Walk the chunk chain to prove the file is complete: it must end
    # with a well-formed IEND chunk. A file cut off mid-stream keeps a
    # valid signature and IHDR but has no IEND, and must be rejected.
    pos = 8
    found_iend = False
    while pos + 8 <= len(blob):
        chunk_len = struct.unpack(">I", blob[pos:pos + 4])[0]
        chunk_type = blob[pos + 4:pos + 8]
        if chunk_type == b"IEND":
            if chunk_len != 0 or pos + 12 != len(blob):
                raise SystemExit("bundled PNG has a malformed IEND chunk: " + path)
            found_iend = True
            break
        pos += 12 + chunk_len
    if not found_iend:
        raise SystemExit("bundled PNG is truncated (no IEND chunk): " + path)


def main():
    check_image(SOURCE)
    os.makedirs(DEST_DIR, exist_ok=True)
    if not os.path.isdir(DEST_DIR):
        raise SystemExit("output path is not a directory: " + DEST_DIR)
    shutil.copyfile(SOURCE, DEST)
    # Post-copy integrity check: the written file must be a complete,
    # byte-identical copy of the validated source, so a partial write
    # or disk error never silently produces a broken entry.
    if os.path.getsize(DEST) != os.path.getsize(SOURCE):
        raise SystemExit(
            "copy incomplete: wrote %d bytes, source is %d bytes: %s"
            % (os.path.getsize(DEST), os.path.getsize(SOURCE), DEST)
        )
    with open(SOURCE, "rb") as src, open(DEST, "rb") as out:
        while True:
            src_block = src.read(65536)
            out_block = out.read(65536)
            if src_block != out_block:
                raise SystemExit("copy mismatch, output corrupt: " + DEST)
            if not src_block:
                break
    print("wrote %s (%d bytes)" % (DEST, os.path.getsize(DEST)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
