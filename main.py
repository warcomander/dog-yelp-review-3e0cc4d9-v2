#!/usr/bin/env python3
"""A dog writes a one-star Yelp review of its owner.

The program writes a single one-line, one-sentence review to
``entry.txt`` inside the output directory.
"""

import argparse
import os

ENTRY = "One star: he stepped on my tail three times this week and called each one an accident, so I'm yelping about it \u2014 and he still hasn't read the reviews."


def is_one_sentence(text):
    """Return True only if *text* is exactly one sentence.

    One sentence here means: non-empty, a single line, contains at
    least one letter, contains no ``?`` or ``!``, and has exactly one
    full stop, which is the final character.
    """
    if not text or not text.strip():
        return False
    if text != text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    if "?" in text or "!" in text:
        return False
    if not any(ch.isalpha() for ch in text):
        return False
    if text.count(".") != 1:
        return False
    if not text.endswith("."):
        return False
    return True


def main():
    parser = argparse.ArgumentParser(description="Write the dog's one-line Yelp review.")
    parser.add_argument(
        "--out-dir",
        default=os.environ.get("MAKEFUN_OUTPUT_DIR", "output"),
        help="Directory to write entry.txt into.",
    )
    args = parser.parse_args()
    if not is_one_sentence(ENTRY):
        raise SystemExit("ENTRY is not a single sentence")
    os.makedirs(args.out_dir, exist_ok=True)
    path = os.path.join(args.out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
