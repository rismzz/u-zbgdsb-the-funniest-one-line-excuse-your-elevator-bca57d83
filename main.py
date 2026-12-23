#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors.

program/v1 gate: UTF-8 text of 1 to 160 characters written to
$MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic, stdlib only, no network.

Voice: the elevator itself, first person, petty and specific — it stopped
to recover from a passenger who pressed every button. Punchline last.
"""

import os

LINE = (
    "Sorry, I stopped between 4 and 5: you pressed every button, "
    "held my doors for a chat, then blamed me — I have cables, "
    "not coping skills."
)

assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars"
assert "\n" not in LINE


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
