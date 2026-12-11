"""Funniest Error Message for Real Life Wins.

Writes the one-sentence error message to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Pure standard library.
"""

import os
import sys

ENTRY = (
    "ERR_UNEXPECTED_ITEM: Unexpected item in the bagging area; "
    "the item is your patience, "
    "so please wait 14 minutes for assistance that is not coming."
)


def main() -> int:
    text = ENTRY.strip()
    words = text.split()
    if len(words) > 25:
        print(f"entry has {len(words)} words, over the 25-word limit", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 180):
        print(f"entry length {len(text)} out of range 1-180", file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        print("entry contains control characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Verify the round-trip: what landed on disk must be the sentence,
    # byte for byte, with no trailing newline added by the writer
    # and no whitespace stripped or added anywhere.
    with open(path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        print("entry.txt does not match the entry byte for byte", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} chars ({len(words)} words) to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
