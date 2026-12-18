"""Grandma's one-liner text, written to /output/entry.txt.

The magnet, unlike some people, shows up every day.
Grandma accepts calls, visits, and casserole dishes.
"""

from pathlib import Path

TEXT = (
    "Your photo is still on my fridge, sweetie; the magnet is "
    "holding up better than you are."
)


def main():
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
