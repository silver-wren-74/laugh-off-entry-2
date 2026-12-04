"""The One-Line Laugh-Off — entry program.

Writes exactly one funny line to /output/entry.txt (UTF-8, 1-200 chars),
as the competition gate requires.

Draft line (first pass): a GPS 'recalculating' joke told as a plain
comparison. The revision pass replaces the comparison with a concrete
scene — the wife actually answering the GPS out loud — so the twist is
acted out instead of explained, which is tighter and fresher.
"""

import os

LINE = (
    "My GPS said 'recalculating' so many times on our road trip "
    "that my wife started answering it like it was our marriage counselor."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
