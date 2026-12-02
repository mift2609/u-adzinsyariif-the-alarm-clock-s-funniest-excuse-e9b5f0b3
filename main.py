#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse.

Writes a single excuse line, spoken by the alarm clock itself, to
<output dir>/entry.txt. Stdlib only. No network, no randomness,
no external dependencies.

Output directory honours the MAKEFUN_OUTPUT_DIR environment variable
and defaults to /output.
"""

import os
import sys

# The one and only entry line. Hard-coded, single sentence, plain text.
EXCUSE = "I stayed up all night watching you sleep. By six, I was tired too."

MAX_CHARS = 100


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)


def main():
    excuse = EXCUSE

    if not excuse or not excuse.strip():
        fail("excuse is empty")
    if excuse != excuse.strip():
        fail("excuse has leading or trailing whitespace")
    if "\n" in excuse or "\r" in excuse:
        fail("excuse must be a single line")
    if len(excuse) > MAX_CHARS:
        fail(f"excuse is {len(excuse)} characters, over the {MAX_CHARS} limit")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(excuse + "\n")

    print(f"wrote {out_path} ({len(excuse)} characters)")


if __name__ == "__main__":
    main()
