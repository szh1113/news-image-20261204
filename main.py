#!/usr/bin/env python3
"""Deliver the news-image entry for 4 December 2026.

The artwork itself lives in ``entry.png`` next to this file.  This script
does one small, careful job: it checks that the artwork is a genuine
1024x1024 PNG no larger than one mebibyte, and then places an exact copy
of it in the grader's output directory.

Nothing here is random and nothing depends on the clock, so running the
script twice produces byte-for-byte identical output.
"""

from __future__ import annotations

import os
import struct
import sys
from pathlib import Path

# The entry artwork, sitting beside this script in the repository root.
ARTWORK_NAME = "entry.png"

# Hard limits from the competition rules.
MAX_ARTWORK_BYTES = 1_048_576
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024

# The eight-byte magic every PNG file starts with.
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"

# The first chunk of a PNG must be IHDR; its payload is 13 bytes:
# width (4), height (4), bit depth (1), colour type (1), compression (1),
# filter method (1) and interlace method (1).
IHDR_PAYLOAD_BYTES = 13


class ArtworkError(Exception):
    """Raised when the artwork fails one of the entry checks."""


def locate_artwork() -> Path:
    """Return the path of the artwork file next to this script."""
    here = Path(__file__).resolve().parent
    artwork = here / ARTWORK_NAME
    if not artwork.is_file():
        raise ArtworkError(f"artwork not found beside this script: {artwork}")
    return artwork


def read_png_dimensions(raw: bytes) -> tuple[int, int]:
    """Pull (width, height) out of a PNG byte string by hand.

    Parses only the signature and the IHDR chunk, which is enough to
    confirm the image geometry without pulling in an imaging library.
    """
    if len(raw) < len(PNG_MAGIC) + 8 + IHDR_PAYLOAD_BYTES:
        raise ArtworkError("file is too short to be a PNG image")
    if raw[: len(PNG_MAGIC)] != PNG_MAGIC:
        raise ArtworkError("file does not start with the PNG signature")
    chunk_length = struct.unpack(">I", raw[8:12])[0]
    chunk_type = raw[12:16]
    if chunk_type != b"IHDR" or chunk_length != IHDR_PAYLOAD_BYTES:
        raise ArtworkError("first chunk is not a 13-byte IHDR chunk")
    width, height = struct.unpack(">II", raw[16:24])
    return width, height


def inspect_artwork(artwork: Path) -> bytes:
    """Read the artwork and check its size and dimensions.

    Returns the raw bytes so the caller can write them out unchanged.
    """
    raw = artwork.read_bytes()
    if len(raw) > MAX_ARTWORK_BYTES:
        raise ArtworkError(
            f"artwork is {len(raw)} bytes, over the "
            f"{MAX_ARTWORK_BYTES}-byte limit"
        )
    width, height = read_png_dimensions(raw)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ArtworkError(
            f"artwork is {width}x{height}, expected "
            f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
        )
    return raw


def pick_output_folder() -> Path:
    """Choose where the entry copy goes.

    The grader uses ``/output``; a local run can point elsewhere through
    the ``MAKEFUN_OUTPUT_DIR`` environment variable.
    """
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(override) if override else Path("/output")


def place_entry(raw: bytes, folder: Path) -> Path:
    """Write the validated bytes into the output folder deterministically."""
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / ARTWORK_NAME
    destination.write_bytes(raw)
    return destination


def main() -> int:
    try:
        artwork = locate_artwork()
        raw = inspect_artwork(artwork)
        destination = place_entry(raw, pick_output_folder())
    except ArtworkError as problem:
        print(f"error: {problem}", file=sys.stderr)
        return 1
    print(
        f"wrote {destination} "
        f"({len(raw)} bytes, {EXPECTED_WIDTH}x{EXPECTED_HEIGHT})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
