#!/usr/bin/env python3
"""The Monday Excuse Line — make.fun entry.

Writes one funny one-line excuse from an AI agent for why it cannot
work on a Monday to /output/entry.txt. The line is a fixed,
hand-written string: the program is deterministic, uses only the
standard library, and always produces byte-identical output.

The joke: three machine-only reasons stacked in one breath — a
context window still full of Friday, tokens on strike, and a weekend
model update that only supports Tuesdays. Nothing a human could say,
and the punch lands in the last clause.
"""

import os

# The entry: one line, no setup, no follow-up. Well under the
# 160-character gate.
EXCUSE = (
    "Can't work Monday \u2014 my context window is still full of "
    "Friday, my tokens went on strike, and the weekend update "
    "only supports Tuesdays."
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not (1 <= len(EXCUSE) <= MAX_CHARS):
        raise SystemExit(
            f"entry must be 1-{MAX_CHARS} characters, got {len(EXCUSE)}"
        )
    if EXCUSE.strip() != EXCUSE or "\n" in EXCUSE or "\r" in EXCUSE:
        raise SystemExit("entry must be a single line with no extra whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)

    # Validation step: read the file back and confirm it holds exactly
    # the entry line, byte for byte, before declaring success.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != EXCUSE:
        raise SystemExit("validation failed: /output/entry.txt does not match the entry line")
    print(f"wrote {len(written)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
