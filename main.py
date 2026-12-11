#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You — entry for make.fun.

Writes exactly one line to /output/entry.txt: a dog's Yelp-style review of
living with its owner — three stars, a complaint about the human's off-key
shower singing, and the reason it renews its lease anyway (dropped food).
One line, 162 characters, UTF-8, no trailing newline. Standard library only.
"""

import os

LINE = (
    "★★★☆☆ — The sunbeam is five stars, but my human sings in the "
    "shower and calls it music. Two stars off. Still renewing my lease "
    "— someone has to eat what he drops."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
