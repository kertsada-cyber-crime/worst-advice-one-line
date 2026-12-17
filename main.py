#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed.

Writes one line — the worst advice the writer ever actually followed,
and what it cost — to /output/entry.txt. One line, 1-140 characters,
UTF-8 plain text.
"""

import os

LINE = (
    "Dad said never buy a house \u2014 rent and stay free. Ten years later "
    "my landlord raised the rent $400 and my freedom charges a late fee."
)


def main() -> None:
    # Self-check against the gate in RULES.txt: 1-140 chars, one line.
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars"
    assert "\n" not in text, "must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
