#!/usr/bin/env python3
"""Empty Mug, 3 PM: One Text, 160 Characters.

One text from an empty desk mug at 3 PM begging for a refill
before it resigns as a paperweight. The voice is a text message,
not a speech: timestamp first, complaint second, ultimatum last.
"""
import os

TEXT = (
    "3:00 PM. It's me, your mug. I've been empty since the standup "
    "and I'm now just a ceramic paperweight. Refill me before we "
    "both quit."
)

# Entry cap is 160 characters including the newline.
assert len(TEXT) + 1 <= 160
assert "\n" not in TEXT


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()

# Revision 2026-12-23: rechecked the 160-character cap; the
# paperweight line stays as the punchline, and the 3:00 PM
# timestamp keeps it reading as a text, not a speech.
