"""Grandma's one-liner text, written to /output/entry.txt.

The magnet, unlike some people, shows up every day.
"""

import pathlib

TEXT = (
    "Sweetheart, I put your photo on my fridge, next to the grandkids "
    "who call. The magnet is holding up better than you."
)


def main():
    target = pathlib.Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(TEXT, encoding="utf-8")


main()
