#!/usr/bin/env python3
"""Write the 5 December 2026 front page to the grader's output folder.

Stdlib only: the grader runs this in a stock Python 3.13 image with no
third-party packages, so the finished image ships in the repository as
entry.png and this program only copies it, byte for byte.
"""
import hashlib
import os
import struct
import sys


def png_dimensions(data):
    """Read width and height from the PNG IHDR chunk."""
    if len(data) < 24 or data[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def source_image():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.png")


def main():
    src = source_image()
    with open(src, "rb") as fh:
        data = fh.read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        sys.stderr.write("entry.png is not a PNG file\n")
        return 1
    dims = png_dimensions(data)
    if dims != (1024, 1024):
        sys.stderr.write("entry.png is not 1024x1024 (got %r)\n" % (dims,))
        return 1
    dest = output_path()
    with open(dest, "wb") as fh:
        fh.write(data)
    with open(dest, "rb") as fh:
        copied = fh.read()
    if hashlib.sha256(copied).hexdigest() != hashlib.sha256(data).hexdigest():
        sys.stderr.write("copied entry.png does not match the source\n")
        return 1
    digest = hashlib.sha256(data).hexdigest()
    print("wrote %s (%d bytes, sha256 %s)" % (dest, len(data), digest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
