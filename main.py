"""Write the one-line Yelp review entry to /output/entry.txt.

The review is by the Sim whose pool ladder the player removed.
"""

import os

ENTRY = (
    "★☆☆☆☆ — I'm his Sim: he removed my pool ladder at 2 a.m., "
    "watched me drown, rage-quit because my ghost kept crying."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
