"""The One-Line Laugh-Off entry.

Writes one funny line to $MAKEFUN_OUTPUT_DIR/entry.txt.

The line: I told my smart speaker a secret and it answered,
"I already told Amazon." The twist is the betrayal: you confide
in the speaker, and it has already snitched to the company that
made it. Short, tight, lands on the first read.
"""

import os
import sys

LINE = 'I told my smart speaker a secret and it answered, "I already told Amazon."'


def main() -> int:
    text = LINE.strip()
    if not 1 <= len(text) <= 200 or not text.strip():
        print("entry fails the 1-200 character gate", file=sys.stderr)
        return 1
    if "\n" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != text:
            print("output does not match the entry", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
