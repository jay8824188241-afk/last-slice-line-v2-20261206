#!/usr/bin/env python3
"""Last Slice, One Line — entry writer for make.fun bounty."""

import os

ENTRY = (
    "Everyone said 'save me a slice' \u2014 congrats, I'm the saved one: "
    "cold, congealed, and emotionally past my expiration date."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry length {len(text)} out of gate range"
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")
    print(text)


if __name__ == "__main__":
    main()
