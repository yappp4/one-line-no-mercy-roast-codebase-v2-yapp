#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes a single brutally honest, funny roast line about a messy codebase
to entry.txt. Pure standard library, deterministic: the same line every run.
"""

import os
import stat
import sys

LINE = (
    "The codebase's only documentation is a TODO from 2019, "
    "a commented-out function, and a README that just says "
    "'it works on my machine'."
)

# The roast works because every detail is a mess a developer has actually
# met at 2am: a stale TODO, dead code left commented-out instead of
# deleted, and a README that shrugs. Three specific flaws, one sentence,
# no filler — the turn is that the "documentation" is the absence of it.
MAX_CHARS = 180


def main() -> int:
    text = LINE.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"line is {len(text)} chars, must be 1-180", file=sys.stderr)
        return 1
    if text != text.splitlines()[0]:
        print("line must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
