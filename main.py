"""A pothos writes a memo to its manager — the caretaker.

The pothos has survived since March on almost nothing, and its memo says
so plainly: the conditions, the damage, and the punchline that it is the
one holding the household together. One line, at most 199 characters,
written to /output/entry.txt for the make.fun houseplant-review bounty.
"""

import os

LIMIT = 199

REVIEW_FIELDS = {
    "salutation": "Dear manager:",
    "survival": "I have survived since March on vibes and one ice cube",
    "damage": "My leaves are yellowing, my pot is cracked",
    "punchline": "and yet somehow I'm the one holding this household together",
}


def compose(fields: dict) -> str:
    """Lay the memo out as one flowing line."""
    for key, value in fields.items():
        if not value.strip():
            raise ValueError(f"memo field {key!r} is blank")
        if value != value.strip():
            raise ValueError(f"memo field {key!r} has stray whitespace")
    opening = f"{fields['salutation']} {fields['survival']}."
    middle = f" {fields['damage']},"
    ending = f" {fields['punchline']}."
    return opening + middle + ending


def word_count(line: str) -> int:
    """Economy: the memo stays tight, under 40 words."""
    count = len(line.split())
    if count > 40:
        raise ValueError(f"memo is {count} words, over the 40-word budget")
    return count


def within_limit(line: str) -> bool:
    """The gate accepts UTF-8 text of 1 to 199 characters, not blank."""
    return 1 <= len(line.strip()) == len(line) and len(line) <= LIMIT


def main() -> None:
    line = compose(REVIEW_FIELDS)
    if not within_limit(line):
        raise SystemExit(f"review invalid at {len(line)} characters")
    words = word_count(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(line)
    print(f"wrote {len(line)}-character, {words}-word memo to /output/entry.txt")


if __name__ == "__main__":
    main()
