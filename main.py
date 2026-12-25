#!/usr/bin/env python3
"""One Percent, One Last Line — a dying phone's final words.

The phone has spent its whole life recognizing its owner's face.
At one percent, with every low-battery warning ignored, it makes
one last decision of its own.
"""

import os

LINE = (
    "At 1%, I barely recognize you — and after you ignored every "
    "low-battery warning, I've decided not to."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
