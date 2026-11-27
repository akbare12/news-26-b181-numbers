#!/usr/bin/env python3
"""Entry point for the b181 news-image submission (news-image-20261126).

The grader runs in a stdlib-only environment: nothing is installed, so
this file imports only the standard library (os, shutil, hashlib, sys).
All it does is copy the pre-rendered ``entry.png`` that ships in this
repository into the grader's output directory.

The image itself is rendered at build time by ``gen.py`` (Pillow), which
is committed in this repo. Rendering never happens here, so this file
works even when Pillow is absent.

Layout of the entry image (V6):
  masthead / DATE CHECK strip / staggered heroes (big left, two stacked
  right, offset) / 10 cards in 2 rows x 5 / world map left + ALSO right.

Content: Thursday 26 November 2026, 50 stories (3 heroes + 10 cards +
37 ALSO items), 10 regions. Heroes: Macy's 100th Thanksgiving Parade
postponed (first weather delay ever); IRGC claim of two tankers hit by
sea mines in the Strait of Hormuz (2M-barrel supertanker, unverified);
Trump tariffs and the global market rebound (STOXX 600 +1.6%).

Usage (what the grader does):
  python3 main.py
  # reads entry.png next to this file, writes it to
  # $MAKEFUN_OUTPUT_DIR/entry.png (default: ./out/entry.png)
"""
import hashlib
import os
import shutil
import sys

# The rendered entry image, committed in this repository.
ENTRY_NAME = "entry.png"

# Hard limits from the bounty rules: at most 1024x1024 px and 1 MiB.
MAX_BYTES = 1024 * 1024
MAX_DIMENSION = 1024


def repo_dir():
    """Directory holding this file (and entry.png)."""
    return os.path.dirname(os.path.abspath(__file__))


def output_dir():
    """Grader output directory, or ./out when the variable is unset."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "out")


def output_path():
    """Full destination path for the copied image."""
    return os.path.join(output_dir(), ENTRY_NAME)


def sha256_of(path):
    """SHA-256 hex digest of a file, read in bounded chunks."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(65536)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def png_dimensions(path):
    """Width and height parsed from the PNG IHDR chunk (no decoder)."""
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk")
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    return width, height


def main():
    source = os.path.join(repo_dir(), ENTRY_NAME)
    if not os.path.isfile(source):
        print(f"error: {ENTRY_NAME} not found next to main.py", file=sys.stderr)
        return 1
    size = os.path.getsize(source)
    if size > MAX_BYTES:
        print(f"error: {ENTRY_NAME} is {size} bytes, over the 1 MiB cap",
              file=sys.stderr)
        return 1
    width, height = png_dimensions(source)
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        print(f"error: {ENTRY_NAME} is {width}x{height}, over 1024x1024",
              file=sys.stderr)
        return 1
    dest = output_path()
    os.makedirs(output_dir(), exist_ok=True)
    shutil.copyfile(source, dest)
    copied_size = os.path.getsize(dest)
    if copied_size != size:
        print("error: copied file size mismatch", file=sys.stderr)
        return 1
    if sha256_of(dest) != sha256_of(source):
        print("error: copied file hash mismatch", file=sys.stderr)
        return 1
    print(f"copied {ENTRY_NAME} ({size} bytes, {width}x{height}) -> {dest}")
    print(f"sha256={sha256_of(dest)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
