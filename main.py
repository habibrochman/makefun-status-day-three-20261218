"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

A 96-line field sample repeats roadmaps, standups, promoted bugs,
99% done and named spinners. One comma and a custody dispute appear
nowhere: the five-minute task is concrete, the family-court twist is
absurd, and "refuses visitation" lands last. Gate: one line, at
most 160 characters (this line: 109).
"""

import os

LINE = (
    "Day three of moving one comma in five minutes: the sentence has "
    "custody of my weekend and refuses visitation."
)

assert 1 <= len(LINE) <= 160, len(LINE)
assert "\n" not in LINE and LINE.strip() == LINE
assert LINE.endswith("refuses visitation.")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
