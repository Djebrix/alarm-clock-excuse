#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse.

Writes a single-line excuse, spoken by the alarm clock itself, to
entry.txt inside $ENTRY_OUTPUT_DIR (default /output).
Python 3 standard library only. Deterministic: same bytes every run.
"""

import os

LINE = "I joined the snooze union. We voted: your 7 a.m. is now officially a rumor."

assert 1 <= len(LINE) <= 100, f"LINE must be 1-100 chars, got {len(LINE)}"


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
