#!/usr/bin/env python3
"""One Line of Earned Pride.

Writes a single quiet, earned moment of pride to /output/entry.txt.
Python 3.13, standard library only, deterministic.
"""

import os

LINE = (
    "Terrence knelt under the sink with a flashlight in his teeth, "
    "gave the last coupling its final turn, and watched the paper towel "
    "stay dry under the pipe before he sat back on his heels."
)


def main() -> None:
    assert LINE.strip(), "line must be non-blank"
    assert 1 <= len(LINE) <= 240, f"line must be 1-240 chars, got {len(LINE)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
