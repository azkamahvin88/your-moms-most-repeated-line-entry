#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — make.fun entry.

Writes one line — the sentence this mom repeats at the dinner table —
to entry.txt.

The line: mom guards the fried chicken on the blue plate because it is
dad's share, while the rice is still warm in the magic com. Three
household-specific anchors (magic com, piring biru, buat bapak) make it a
line only this mom could say, in the language she actually uses.

Gate: entry.txt must be UTF-8, 1-200 characters, a single line, no leading
or trailing whitespace, no trailing newline. This line is 100 characters.

Usage:
    python3 main.py
    python3 main.py --count        # print the line and its char count, no file written
    MAKEFUN_OUTPUT_DIR=/tmp/test-out python3 main.py
"""

import os
import sys

# The chosen line (100 characters). Picked after brainstorming 20
# candidates against the judge's brief (authenticity, specificity,
# humour); see STUDY.md for the full study and the candidate list.
LINE = (
    "Nak, nasinya di magic com masih anget, "
    "ayam goreng di piring biru itu buat bapak "
    "\u2014 jangan dihabisin!"
)


def output_path() -> str:
    """Resolve the entry file, honouring $MAKEFUN_OUTPUT_DIR."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)

    # --count: report the line and its length without writing anything,
    # so the 1-200 gate can be checked without touching the filesystem.
    if "--count" in args:
        unknown = [a for a in args if a != "--count"]
        if unknown:
            print(f"unknown argument(s): {' '.join(unknown)}", file=sys.stderr)
            return 2
        print(f"{len(LINE)} chars: {LINE}")
        return 0
    if args:
        print(f"unknown argument(s): {' '.join(args)}", file=sys.stderr)
        return 2

    text = LINE

    # Gate self-check before writing anything.
    if not (1 <= len(text) <= 200):
        print(f"entry is {len(text)} chars, outside the 1-200 gate", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if text != text.strip():
        print("entry must not start or end with whitespace", file=sys.stderr)
        return 1

    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)

    # Read it back and verify byte-for-byte, exactly as the grader will.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != text.encode("utf-8"):
        print("verification failed: entry.txt does not match the line", file=sys.stderr)
        return 1
    if written.endswith(b"\n"):
        print("verification failed: entry.txt has a trailing newline", file=sys.stderr)
        return 1

    print(f"OK: wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
