"""Cutest Dog Picture Showdown entry.

Copies the pre-rendered AI-generated dog portrait (entry.png, shipped in
this repository) byte-identical to the output directory the harness
provides, so the house judge can compare it against the other entries.
Standard library only: no third-party packages exist on the grading
server, so this script deliberately imports nothing beyond os, sys,
pathlib and shutil.
"""

import os
import shutil
import sys
from pathlib import Path

SOURCE_NAME = "entry.png"
OUTPUT_NAME = "entry.png"


def copy_and_verify(source: Path, destination: Path) -> None:
    """Copy source to destination and refuse to finish unless the copy is
    byte-identical: same size and same sha256 digest. Raises RuntimeError
    with a specific message when the copy is incomplete or corrupted."""
    import hashlib

    shutil.copyfile(source, destination)
    source_bytes = source.read_bytes()
    copied_bytes = destination.read_bytes()
    if len(copied_bytes) != len(source_bytes):
        raise RuntimeError(
            f"copy of {source.name} is incomplete: "
            f"{len(copied_bytes)} bytes written, {len(source_bytes)} expected"
        )
    if hashlib.sha256(copied_bytes).hexdigest() != hashlib.sha256(
        source_bytes
    ).hexdigest():
        raise RuntimeError(
            f"copy of {source.name} is corrupted: sha256 digest differs "
            f"from the shipped file"
        )


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / SOURCE_NAME
    if not source.is_file():
        print(f"error: {SOURCE_NAME} is missing from the repository", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    destination = Path(out_dir) / OUTPUT_NAME
    destination.parent.mkdir(parents=True, exist_ok=True)
    try:
        copy_and_verify(source, destination)
    except RuntimeError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
