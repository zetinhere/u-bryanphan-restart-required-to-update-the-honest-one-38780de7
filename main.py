#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup — make.fun entry.

Writes one line, under 200 characters, to /output/entry.txt.

The line: the restart popup arrives at 2 a.m. just as the flow state
finally showed up, and it is honest about what dies — the 40 unsaved
tabs and the flow state itself — and admits its own snooze button was
never real. The cruelty is specific: it is not the update that hurts,
it is the timing, and the fake choice.
"""

import os

LINE = (
    "Restart required to install updates. Your 40 unsaved tabs and the "
    "2 a.m. flow state you finally found will not survive. 'Remind me "
    "later' was never a real button \u2014 you have 10 minutes to grieve."
)


def main() -> int:
    # Fail loudly instead of shipping an entry the gate would reject:
    # the sealed scorer only judges UTF-8 text of 1 to 199 characters.
    if not (1 <= len(LINE) <= 199) or not LINE.strip():
        raise ValueError("entry line fails the 1-199 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    # Read back what we wrote: the gate compares the file, not the
    # constant, so a stray newline or encoding slip must fail here.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != LINE:
            raise ValueError("entry.txt does not match the intended line")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
