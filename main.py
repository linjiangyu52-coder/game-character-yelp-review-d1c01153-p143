"""Write the one-line Yelp review to /output/entry.txt.

The reviewer is a romanceable game character whose player quick-saves
before every dialogue choice, so she has lived every version of the
proposal scene -- acceptance, rejection, and flight -- in a single
afternoon, flowers and all.
"""

import os
import sys

REVIEW = (
    "★☆☆☆☆ He quick-saves before I answer anything, so I've accepted, "
    "rejected, and fled his proposal in one afternoon — he brought "
    "flowers to all three. Would not be romanced again."
)

MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Return the cleaned line, or raise if it breaks the gate rules."""
    cleaned = " ".join(line.split())
    if not cleaned:
        raise ValueError("review is empty")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(f"review is {len(cleaned)} chars, over {MAX_CHARS}")
    if "★" not in cleaned:
        raise ValueError("review carries no star rating")
    return cleaned


def write_entry(line: str, path: str = OUTPUT_PATH) -> None:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


def main() -> int:
    try:
        line = validate(REVIEW)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    write_entry(line)
    print(line)
    print(f"({len(line)} characters, written to {OUTPUT_PATH})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
