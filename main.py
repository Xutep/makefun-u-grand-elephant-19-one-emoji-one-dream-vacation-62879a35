#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One Emoji, One Dream Vacation.

Writes exactly one emoji to /output/entry.txt: Mount Fuji.

Why Mount Fuji: the judge wants a single emoji that makes a stranger want
to book the flight. A snow-capped mountain at sunrise is a postcard in one
glyph -- a specific place, a specific dream (standing beneath Fuji at dawn),
not a generic beach every other entry sends. It reads instantly anywhere:
no words, no explanation, just the mountain.
"""

import os

EMOJI = "\U0001F5FB"  # MOUNT FUJI
OUTPUT_PATH = "/output/entry.txt"


def write_entry():
    """Write the single emoji, then read it back and prove it is exactly
    one character: a stray newline or a second glyph would fail the bounty
    gate, so the entry checks its own output instead of trusting it."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EMOJI)
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    assert written == EMOJI, f"expected exactly {EMOJI!r}, got {written!r}"
    return written


def main():
    write_entry()


if __name__ == "__main__":
    main()
