#!/usr/bin/env python3
"""Tiny holiday for today: writes one invented holiday to /output/entry.txt.

Deterministic: the same text is written on every run.
"""

import os

HOLIDAY = (
    "Sock Drawer Truce Day: make peace with your odd socks and wear "
    "the mismatched pair out like you meant it."
)
# Verified: 105 characters, inside the 1-140 gate, no trailing newline.


def main() -> None:
    text = HOLIDAY
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
