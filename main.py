#!/usr/bin/env python3
"""Entry program for the make.fun bounty
"Sum up 5 December's world news in one image" (news-image-20261205).

It produces one picture summing up the world news of Saturday
5 December 2026 and writes it to /output/entry.png.

The picture is a fixed asset in this repository,
assets/news-20261205.png, drawn by tools/build_image.py from that
day's reporting: a tunnel fire in Fujian kills 26, gunmen storm the
Reko Diq mine in Pakistan, Trump names Mike Waltz press secretary,
China's Tianwen-2 probe grabs its first asteroid samples, the Saudi
coalition announces a decisive military response to the Houthis, Gambia votes as
Barrow seeks a third term, the MI6 chief warns of AI's catastrophic
risks, and Hegseth calls a $1.5 trillion defence budget the bare
minimum.

This program only copies that asset, byte for byte, so every run
writes the same bytes. It uses the Python standard library alone,
touches no network, reads no clock and rolls no dice.
"""

import hashlib
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASSET = HERE / "assets" / "news-20261205.png"

LIMIT_BYTES = 1024 * 1024
LIMIT_SIDE = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def fail(message):
    """Print an error and stop with a non-zero exit code."""
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def png_size(path):
    """Width and height from a PNG file's IHDR chunk."""
    with path.open("rb") as handle:
        head = handle.read(33)
    if len(head) < 33 or head[:8] != PNG_SIGNATURE:
        fail(f"{path} is not a PNG file")
    return struct.unpack(">II", head[16:24])


def target_path():
    """The grader reads /output/entry.png; locally, ./output/."""
    graded = Path("/output")
    if graded.is_dir():
        return graded / "entry.png"
    local = HERE / "output"
    local.mkdir(parents=True, exist_ok=True)
    return local / "entry.png"


def main():
    if not ASSET.is_file():
        fail(f"missing asset: {ASSET}")
    asset_bytes = ASSET.stat().st_size
    if asset_bytes > LIMIT_BYTES:
        fail(f"asset is {asset_bytes} bytes, over the 1 MiB limit")
    width, height = png_size(ASSET)
    if width > LIMIT_SIDE or height > LIMIT_SIDE:
        fail(f"asset is {width}x{height}, over 1024x1024")
    destination = target_path()
    payload = ASSET.read_bytes()
    destination.write_bytes(payload)
    digest = hashlib.sha256(payload).hexdigest()
    written = destination.stat().st_size
    if written != asset_bytes:
        fail("copy changed size")
    print(f"wrote {destination} ({written} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
