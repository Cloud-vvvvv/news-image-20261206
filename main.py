#!/usr/bin/env python3
"""make.fun entry: Sum up 6 December's world news in one image.

The simplest allowed form for this bounty: the program copies the
pre-rendered image held in this repository to the grader's output
directory as entry.png.

- Standard library only, no network, no randomness, no wall-clock time.
- Two runs write the same bytes (a byte copy of entry.png).
- Output: $MAKEFUN_OUTPUT_DIR/entry.png (the grader sets this to
  /output); locally, if that is unset and /output does not exist,
  ./output/entry.png is used instead.
- The image is 1024x1024 PNG, 123,037 bytes, under the 1 MiB limit.
  (Rebuilt 2026-12-06 ~11:30 Beijing in a fresh session, with news
  re-verified that morning; entry-v2.png is rendered by build_image_v2.py.)
"""
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry-v2.png"
NAME = "entry.png"


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return HERE / "output"


def main() -> int:
    if not SRC.is_file():
        print("entry-v2.png missing next to main.py", file=sys.stderr)
        return 1
    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / NAME
    data = SRC.read_bytes()
    # Write to a fresh file (never copy the read-only repo mode over).
    with open(out, "wb") as f:
        f.write(data)
    os.chmod(out, 0o644)
    print(f"wrote {out} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
