#!/usr/bin/env python3
"""Entry program for news-image-20261204 (Python 3.13, stdlib only).

The image is the entry.png beside this file, drawn for this entry in
the build session. The program copies it to the output directory so
the grader sees exactly those bytes.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for
/output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def picture_size(path):
    """Width and height of a PNG from its IHDR chunk, else None."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)

    # The grader runs the program twice and both runs must write the
    # same bytes: confirm the copy is byte-identical to the source.
    with open(src, "rb") as a, open(dst, "rb") as b:
        if a.read() != b.read():
            print("gate: copied entry.png differs from the source", file=sys.stderr)
            raise SystemExit(1)

    size = os.path.getsize(src)
    dims = picture_size(src)
    problems = []
    if size > MAX_BYTES:
        problems.append(f"entry.png is {size} bytes (max {MAX_BYTES})")
    if dims is None:
        problems.append("entry.png is not a PNG whose size can be read")
    elif dims[0] > MAX_WIDTH or dims[1] > MAX_HEIGHT:
        problems.append(
            f"entry.png is {dims[0]}x{dims[1]} pixels "
            f"(max {MAX_WIDTH}x{MAX_HEIGHT})"
        )
    for problem in problems:
        print(f"gate: {problem}", file=sys.stderr)


if __name__ == "__main__":
    main()
