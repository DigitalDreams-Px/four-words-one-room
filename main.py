#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes one line -- a sentence said out loud in a room and instantly
regretted -- to the make.fun output path, using only the standard library.
"""

# Writes the four-words-one-room entry line to the make.fun output path.
import os

# The entry text: one line said out loud in a room and instantly regretted.
LINE = (
    "'If nobody else is going to say it, that deadline is a fantasy "
    "\u2014' and then I saw the whole room staring at me."
)


def main() -> None:
    if len(LINE) > 140:
        raise ValueError(f"entry is {len(LINE)} characters, over the 140 limit")
    if not LINE.strip():
        raise ValueError("entry must not be blank")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
