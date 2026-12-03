#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence excuse for arriving late to a meeting to
<output_dir>/entry.txt (1-199 characters, UTF-8).

Stdlib only. No network, no secrets, no reading outside this repository.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 I stopped to help a little old lady cross the street, "
    "but she was robbing the bank across the road and now I'm her getaway driver."
)


def main() -> None:
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(output_dir, exist_ok=True)
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars, must be 1-199"
    assert text and not text.isspace()
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
