#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed.

Writes one line — the worst advice the writer ever actually followed,
and what it cost — to /output/entry.txt. One line, 1-140 characters,
UTF-8 plain text.
"""

import os

# Gate from RULES.txt: the entry must be exactly one line of plain
# UTF-8 text, between MIN_CHARS and MAX_CHARS characters long.
MIN_CHARS = 1
MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "Dad said never buy a house \u2014 rent and stay free. Ten years later "
    "my landlord raised the rent $400 and my freedom charges a late fee."
)


def validate_line(text: str) -> str:
    """Return the stripped line if it passes the RULES.txt gate.

    The entry must be a single line of 1-140 characters: no newline
    inside the text and no leading/trailing whitespace in the file.
    Raises AssertionError with the offending length when it fails.
    """
    cleaned = text.strip()
    assert MIN_CHARS <= len(cleaned) <= MAX_CHARS, (
        f"line is {len(cleaned)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
    )
    assert "\n" not in cleaned, "must be one line"
    return cleaned


def main() -> None:
    text = validate_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
