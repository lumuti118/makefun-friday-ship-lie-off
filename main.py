#!/usr/bin/env python3
"""The Friday Ship Lie-Off entry: one line, 140 chars or fewer.

Writes the line to /output/entry.txt (or $OUTPUT_DIR/entry.txt for
local testing). The line is the most convincing lie a developer tells
themselves right before shipping on a Friday.
"""

import os

LINE = (
    "It's Friday, the tests pass on my machine, and the rollback plan "
    "is just me, awake, watching the dashboard all weekend."
)


def main() -> None:
    # Sealed gate: /output/entry.txt must be UTF-8 text of 1 to 140
    # characters, not only white space, on a single line.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, gate is 1-140"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only white space"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
