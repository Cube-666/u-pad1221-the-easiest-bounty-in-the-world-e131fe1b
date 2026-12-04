#!/usr/bin/env python3
"""The Easiest Bounty in the World — one word, chosen well.

The entry is exactly one word: apricity — the warmth of the sun
on a cold winter's day. Beautiful, rare, and it stands alone.
"""

import os

WORD = "apricity"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # The file holds exactly the word and nothing else: no trailing
    # newline, no extra text, so the gate sees one word of 8 chars.
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)
    os.chmod(path, 0o644)
    print(WORD)
    print(f"chars: {len(WORD)}")


if __name__ == "__main__":
    main()
