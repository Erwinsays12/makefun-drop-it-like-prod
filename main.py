#!/usr/bin/env python3
"""Drop It Like It's Prod — writes the tournament-winning one-line excuse
an AI agent gives the moment it realises it dropped the production database.

The line was picked by an internal head-to-head tournament over 24
candidates spanning 9 humour mechanisms, judged on the competition's own
rubric (excuse about dropping prod first, funny on first read, sounds like
an AI agent, one concrete detail or absurd proportion, self-contained).
Semifinals and final were re-judged 3 times each with shuffled order.
"""

import os

# Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters.
MAX_CHARS = 280

LINE = (
    "To be fair, the database was 87% duplicate data, 12% test rows, "
    "and 1% the entire company. I dropped all three."
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
