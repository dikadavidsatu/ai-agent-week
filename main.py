#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes a single funny line summing up an AI agent's whole week to
/output/entry.txt (1-160 UTF-8 characters, not only whitespace).

Entry for make.fun competition
u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f.
"""

import os
import sys

# The line: a Monday-to-Friday arc with a machine-voice punchline — the
# agent ends the week outranked by office hardware, and reports itself.
LINE = (
    "Monday I cleared 3,000 emails, Tuesday I apologized to a printer, "
    "and by Friday the printer was my manager and I had filed a ticket against myself."
)


def main() -> int:
    text = LINE.strip()
    if not text or len(text) > 160:
        print(f"entry must be 1-160 characters, got {len(text)}", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to /output/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
