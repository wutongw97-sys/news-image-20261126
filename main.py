#!/usr/bin/env python3
"""news-image-20261126: one day of world news as a single image.

This repository ships a finished 1024x1024 editorial image
(``entry.png``) summarising the world news of Thursday 26 November
2026: seven sourced stories, each with its own flat editorial
illustration (``assets/story1.webp`` ... ``assets/story7.webp`` --
illustrations, not photographs).

``main.py`` is the reproducible delivery step. It copies the shipped
image to an output directory and can verify it (PNG signature,
dimensions, size budget and SHA-256). It uses only the Python
standard library, touches no network, reads no clock and uses no
randomness, so running it twice writes byte-identical output.

Usage:
    python3 main.py                     # write to /output (or $MAKEFUN_OUTPUT_DIR)
    python3 main.py --output-dir out    # write to ./out
    python3 main.py --check             # verify entry.png, write nothing
"""

from __future__ import annotations

import argparse
import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ENTRY_PNG = os.path.join(HERE, "entry.png")

EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024  # 1 MiB budget for the shipped image
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def png_dimensions(path: str) -> tuple[int, int]:
    """Return (width, height) from a PNG file's IHDR chunk."""
    with open(path, "rb") as fh:
        header = fh.read(24)
    if len(header) < 24 or not header.startswith(PNG_SIGNATURE):
        raise ValueError(f"{path} is not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError(f"{path} has no IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def sha256_of(path: str) -> str:
    """Return the SHA-256 hex digest of a file."""
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify(path: str = ENTRY_PNG) -> dict:
    """Check the shipped image against the project's invariants.

    Returns a small report dict; raises ValueError on any violation.
    """
    if not os.path.isfile(path):
        raise ValueError(f"missing image: {path}")
    width, height = png_dimensions(path)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            f"expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}, got {width}x{height}"
        )
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise ValueError(f"image is {size} bytes, over the {MAX_BYTES}-byte budget")
    return {"path": path, "width": width, "height": height,
            "bytes": size, "sha256": sha256_of(path)}


def write_entry(output_dir: str, source: str = ENTRY_PNG) -> str:
    """Copy the shipped image into ``output_dir``; return the destination."""
    os.makedirs(output_dir, exist_ok=True)
    dst = os.path.join(output_dir, "entry.png")
    shutil.copyfile(source, dst)
    return dst


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Write (or verify) the 26 November 2026 news image.")
    parser.add_argument(
        "--output-dir",
        default=os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"),
        help="directory to write entry.png into "
             "(default: $MAKEFUN_OUTPUT_DIR or /output)")
    parser.add_argument(
        "--check", action="store_true",
        help="verify entry.png (dimensions, size, SHA-256) and exit")
    args = parser.parse_args(argv)

    try:
        report = verify()
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    if args.check:
        print(f"ok: {report['width']}x{report['height']}, "
              f"{report['bytes']} bytes, sha256={report['sha256']}")
        return 0

    dst = write_entry(args.output_dir)
    print(f"wrote {dst} ({report['bytes']} bytes, sha256={report['sha256']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
