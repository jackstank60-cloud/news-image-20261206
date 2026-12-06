"""Entry point for the 6 December 2026 world-news image.

Copies the pre-drawn entry.png (next to this file) into the output
directory. Standard library only, no network, no clock, no randomness,
so two runs write byte-identical output.

The output directory comes from the MAKEFUN_OUTPUT_DIR environment
variable, or the first command-line argument, or "out" by default.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    if len(sys.argv) > 1:
        out_dir = sys.argv[1]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    source = os.path.join(HERE, "entry.png")
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    print("wrote " + target)


if __name__ == "__main__":
    main()
