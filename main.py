"""The Funniest One-Line Excuse for Hitting Snooze.

Writes exactly one line (max 120 characters) to /output/entry.txt.
The excuse: a dream promotion to rich makes waking up a voluntary pay cut.
"""

import os

LINE = (
    "I hit snooze because my dream just made me rich, and getting up "
    "felt like volunteering for a pay cut."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, f"line must be 1-120 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
