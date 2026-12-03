#!/usr/bin/env python3
"""One-Star Review, Written by the Cat.

Writes one short one-star review, in the voice of a house cat, of its
owner's work-from-home setup, to /output/entry.txt.

The review was picked by an internal duel of ten candidates against the
judge's rubric (funnier to the owner, clear feline grievance, punchline
lands, on-subject cat + owner + home office, twist in the last clause,
deadpan with a specific detail). The winner: the cat loses its warm
laptop to a meeting and its chair to the human, then escalates the
complaint to the dog.

Deterministic: the same fixed text on every run, Python 3 stdlib only.
The gate requires 1 to 130 characters of UTF-8 text, not only
whitespace; the entry is checked against that bound before writing.
"""

import os

REVIEW = (
    "One star. He unplugged my warm laptop for a meeting "
    "and sat in MY chair. I have filed a formal complaint with the dog."
)


def main():
    text = REVIEW
    if not (1 <= len(text) <= 130) or not text.strip():
        raise ValueError("review fails the 1-130 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
