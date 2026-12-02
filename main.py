#!/usr/bin/env python3
# Standup Alibi Sprint — make.fun one-liner entry.
# Design note: the winning alibi works because the excuse is absurdly
# specific (a watermelon exactly sink-sized) yet impossible to disprove.
"""Standup Alibi Sprint entry.

Writes the tournament-winning one-line excuse for missing the morning
standup to /output/entry.txt (no trailing newline, 143 characters).

Winner of an 18-candidate tournament (10 local + 8 Hermes candidates,
round-robin top-8 + rebuild challengers): undefeated at 10-0.
See CANDIDATES.md and TOURNAMENT.md for the full field and results.
"""

import os

ENTRY = (
    "I missed standup because I bought a watermelon that was exactly "
    "the same diameter as my sink, and it\u2019s been airtight and "
    "mocking me since 8 AM."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

# Footer note: output is a single line with no trailing newline,
# exactly 143 characters — the competition's one-line format.
