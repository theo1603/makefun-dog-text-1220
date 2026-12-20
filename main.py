#!/usr/bin/env python3
"""The Funniest Text Your Dog Would Send You.

Writes one line, at most 160 characters, to /output/entry.txt: a text
message from a dog to its owner, announcing that the owner's left shoe
has been buried as a hostage and listing the ransom demands.

Deterministic, stdlib only, no network, no input.
"""

import os

LINE = (
    "hi. i buried your left shoe as a hostage. demands: one rotisserie "
    "chicken, no bath, silence about the vacuum dent. proof of life "
    "costs a cheese cube."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
