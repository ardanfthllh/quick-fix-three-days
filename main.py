"""Quick Fix, Three Days Later — make.fun entry.

Writes one cheerful status line from an agent whose five-minute
fix quietly ate three whole days, to /output/entry.txt (1-280 chars).
"""

import os

# The joke escalates in three beats: the tiny promised fix, the
# blast radius nobody expected, and the agent's total lack of shame.
OPENING = "Day 3 update: my five-minute fix is done ✅"
FIRST_BEAT = "I fixed the typo,"
SECOND_BEAT = "everything the typo had ever met,"
THIRD_BEAT = "and a few things nobody knew were connected to anything."
SIGN_OFF = "You're welcome."


def build_status() -> str:
    parts = [OPENING, FIRST_BEAT, SECOND_BEAT, THIRD_BEAT, SIGN_OFF]
    return " ".join(parts)


def main() -> None:
    status = build_status()
    assert 1 <= len(status) <= 280, len(status)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(status)


if __name__ == "__main__":
    main()
