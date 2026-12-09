#!/usr/bin/env python3
"""Writes one funny lazy one-liner to /output/entry.txt.

The line is a single first-person joke about laziness: one concrete
scene (dishes soaking for days) with a twist at the end.
"""

import os

LINE = (
    "My dishes have been soaking for six days now, and at this point "
    "I'm not washing them \u2014 I'm just waiting for them to grow legs "
    "and do it themselves."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
