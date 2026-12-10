#!/usr/bin/env python3
"""Write the competition entry to /output/entry.txt.

Entry for make.fun bounty:
Letter to Your Future Self: One Crypto Lesson
(slug: u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc)
"""

import os

ENTRY = (
    "Dear future me, remember the airdrop you sold for $40, proud of "
    "the quick win, then watched it pass $4,000? It felt clever. The "
    "$3,960 was the tuition. Let it grow before you pick it. "
    "\u2014 Past you"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
