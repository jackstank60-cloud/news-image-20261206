#!/usr/bin/env python3
"""Entry point for the make.fun bounty
"Sum up 6 December's world news in one image".

Standard library only: the grader runs the program in a fresh container
with nothing installed, so it must not need Pillow or any other package.
The image itself (entry.png, 1024x1024, drawn by draw_entry.py) is held
in this repository, and this program just copies it to the output dir,
exactly the simplest entry the competition's own kit describes.

Deterministic: the same bytes in, the same bytes out, every run.

Output: /output/entry.png when /output exists (the bounty harness),
otherwise output/entry.png next to this file.
"""

import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"


def main():
    out_dir = Path("/output") if Path("/output").is_dir() else HERE / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.png"
    shutil.copyfile(SRC, out)
    print(f"Wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
