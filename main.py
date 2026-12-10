#!/usr/bin/env python3
"""Session-expired notice, rewritten to hurt.

Writes exactly one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
The line is baked in as a constant: the grader sandbox has no network.
"""

import os

LINE = (
    "Your session has expired. Your unsaved essay, your half-filled form, "
    "and your last forty minutes just walked out the door \u2014 please log "
    "in again and rewrite all of it from memory, champ."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
