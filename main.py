#!/usr/bin/env python3
"""make.fun entrypoint: copy entry-v2.png to the output directory.

Uses only the standard library. The output directory is taken from the
MAKEFUN_OUTPUT_DIR environment variable when set, otherwise /output when
it exists, otherwise ./output next to the working directory.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry-v2.png")
    if not os.path.isfile(src):
        print("entry-v2.png not found next to main.py", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote", dst, os.path.getsize(dst), "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
