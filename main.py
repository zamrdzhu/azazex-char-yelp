"""Write the one-line Yelp review entry.

The reviewer is a Sim: a character whose whole life is build-mode
decisions made by someone else, which is exactly why the missing
pool ladder and the deleted door sting more than any boss fight.
"""

import os

REVIEW = (
    "★☆☆☆☆ You removed my pool ladder, deleted my door, then watched "
    "me wave, starve and wet myself: five stars for creativity, one "
    "for being my god. —Your Sim"
)


def main() -> None:
    # The gate allows 1..199 characters; fail loudly rather than
    # ever writing a line the judge would never get to read.
    assert 1 <= len(REVIEW) <= 199, len(REVIEW)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
