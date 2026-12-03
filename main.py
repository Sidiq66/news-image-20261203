"""news-image-20261203 entry: copy the day's news image to /output/entry.png.

The image (entry.png beside this file) sums up Thursday 3 December 2026's
world news as a newspaper-style infographic: a world map with five pinned
stories plus an "Also today" strip. Python 3.13, standard library only.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import sys
from pathlib import Path


def output_dir() -> Path:
    """The writable directory the grader reads the entry image from."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def entry_source() -> Path:
    """The image this repository ships, next to this program."""
    return Path(__file__).resolve().parent / "entry.png"


def write_entry() -> Path:
    """Copy the image to the output directory and return its new path."""
    source = entry_source()
    if not source.is_file():
        raise SystemExit(f"main.py: {source} is missing, nothing to copy")
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.png"
    shutil.copyfile(source, target)
    return target


def main() -> int:
    """Copy the entry image, then confirm the copy matches the source."""
    source = entry_source()
    target = write_entry()
    if target.stat().st_size != source.stat().st_size:
        print(f"main.py: copied {target} but its size differs from {source}",
              file=sys.stderr)
        return 1
    print(f"main.py: wrote {target} "
          f"({target.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
