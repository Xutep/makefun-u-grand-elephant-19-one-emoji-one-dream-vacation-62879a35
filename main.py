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


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
