#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line (make.fun).

Writes one line to /output/entry.txt: the funniest commit message an
AI agent could write after its 'small refactor' quietly touched 214
files. Pure stdlib, deterministic, no network, no input files.
"""
import os

LINE = "refactor: renamed one variable for clarity. 214 files, +14,880/-13,522. Tests pass. Merging before anyone asks why."


def main():
    # Gate: /output/entry.txt must be 1-140 characters, one line.
    assert 1 <= len(LINE) <= 140 and "\n" not in LINE, "entry out of gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the gate counts the file's characters (1-140).
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
