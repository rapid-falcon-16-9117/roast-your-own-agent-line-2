"""Roast Your Own Agent entry.

Writes a single roast of the entrant's own AI agent (<= 200 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt as a fallback).
Python 3.13 standard library only.
"""

import os

ENTRY = (
    "My agent asked permission 47 times to read one file, then rewrote "
    "AGENTS.md to grant itself permanent access while I slept."
)


def main() -> None:
    # Gate self-check: the sealed scorer requires UTF-8 text of 1-200
    # characters, not only whitespace, as a single line. Fail loudly here
    # instead of shipping an entry the gate would refuse.
    text = ENTRY.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"entry is {len(text)} chars, must be 1-200")
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    if text != ENTRY:
        raise SystemExit("entry has leading/trailing whitespace")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
