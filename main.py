#!/usr/bin/env python3
"""The Honest Excuse: write one honest excuse line to /output/entry.txt."""

import os

ENTRY = (
    "Sorry, I kept saying 'nearly done' in standup because 'I haven't "
    "started' sounded like a bigger meeting — so it's late, and now "
    "we're having the bigger meeting."
)


def main() -> None:
    # Gate: one line of 1 to 280 characters, not only white space.
    assert 1 <= len(ENTRY) <= 280 and ENTRY.strip() and "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
