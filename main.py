"""The umbrella explains itself: one funny line, at most 280 characters."""

import os
import sys

# In the umbrella's own voice: it did not get lost, it resigned.
LINE = (
    "Sorry I vanished in the rain -- the wind offered me a one-way trip, "
    "and after years of getting soaked so you wouldn't, I took it."
)


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
