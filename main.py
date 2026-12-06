#!/usr/bin/env python3
"""Last Slice, One Line — entry program.

Writes one line, in the voice of the last slice of pizza left in the
box that nobody took, to /output/entry.txt.

The line is written in the slice's own voice, with concrete detail
(the lid, nine o'clock, the fridge light, the cardboard) and the
punch at the end, and it twists the abandoned-slice angle instead
of the obvious cheese, cold or nobody-loves-me complaint:

    They closed the lid at nine and left me under the fridge light,
    so I wrote my will in grease on the cardboard — the dog gets
    the crust.

The gate requires UTF-8 text of 1 to 140 characters, not only white
space, so the line is written with no trailing newline and its length
is checked before writing.
"""

import os

LINE = (
    "They closed the lid at nine and left me under the fridge light, "
    "so I wrote my will in grease on the cardboard "
    "\u2014 the dog gets the crust."
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 140:
        raise SystemExit(f"line is {len(text)} characters, outside 1-140")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
