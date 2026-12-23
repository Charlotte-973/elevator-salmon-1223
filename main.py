#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors.

Revised mechanics: the grudge is concrete and sensory from the first
words -- a named department, a named floor, salmon microwaved at an
exact time (12:04), and the insult of riders pinching their noses at a
smell they created. The elevator's revenge only arrives in the back
half, and the final verb ("marinate") turns the trapped car into the
cooking vessel, so the punchline lands on the last words.
"""

import os

LINE = (
    "Accounting on 9 microwaves salmon at 12:04, then rides me down "
    "pinching their noses, so I stopped between floors to let them "
    "marinate in it."
)


def checked_line() -> str:
    """Return the entry line after validating the competition constraints."""
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE == LINE.strip(), "no leading/trailing padding"
    # Concrete details the joke relies on.
    for detail in ("Accounting on 9", "salmon at 12:04", "pinching their noses", "between floors", "marinate in it"):
        assert detail in LINE, detail
    return LINE


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(checked_line())


if __name__ == "__main__":
    main()
