"""Funniest one-line excuse for being late (120 character gate).

Dry, human and specific: a lift, a toddler, a staring contest the
narrator could not honourably abandon. No traffic, alarm or cat.
"""

import os

ENTRY = (
    "My neighbour's toddler locked eyes with me in the lift and I "
    "couldn't be the first to look away."
)


def main() -> None:
    # Self-check: single line inside the 120 character gate.
    assert 1 <= len(ENTRY) <= 120
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
