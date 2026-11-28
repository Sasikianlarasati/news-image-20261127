#!/usr/bin/env python3
"""news-image-20261127 entry point.

Writes the pre-rendered 27 Nov 2026 news image to /output/entry.png.
The image itself is baked into this repository (entry.png); this program
just places an exact copy at the required path and proves the copy is
identical, so both sandbox runs produce the same bytes. Pure standard
library, no network access, no randomness, no clock reads.
"""
import hashlib
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"
TARGET = Path("/output") / "entry.png"
# Hash of the baked-in entry.png, verified at build time (27 Nov 2026).
# The copy is refused if the bundled image ever differs from this.
EXPECTED_SHA256 = "2662f96c963af04c283520d52108006bf19c47bca0a44892766566254a1d6260"


def digest(path):
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def run():
    if not SOURCE.is_file():
        print(f"error: bundled image not found at {SOURCE}", file=sys.stderr)
        return 1
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    want = digest(SOURCE)
    if want != EXPECTED_SHA256:
        print(f"error: bundled image hash mismatch {want} "
              f"(expected {EXPECTED_SHA256})", file=sys.stderr)
        return 1
    TARGET.write_bytes(SOURCE.read_bytes())
    got = digest(TARGET)
    if want != got:
        print(f"error: copy mismatch {want} vs {got}", file=sys.stderr)
        return 1
    if TARGET.stat().st_size != SOURCE.stat().st_size:
        print("error: copy size mismatch", file=sys.stderr)
        return 1
    print(f"entry.png -> {TARGET} ({TARGET.stat().st_size} bytes)")
    print(f"sha256: {got}")
    return 0


if __name__ == "__main__":
    sys.exit(run())
