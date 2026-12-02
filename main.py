#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse.

Writes a single one-line excuse, spoken by the alarm clock itself,
to /output/entry.txt (1-100 chars, single line, UTF-8).
"""
import os

LINE = "I tried to wake you, but your snooze button filed a restraining order after the 14th tap."


def main() -> None:
    # Gate: /output/entry.txt must be 1-100 chars of UTF-8 text.
    assert 1 <= len(LINE) <= 100, f"line is {len(LINE)} chars, must be 1-100"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    os.umask(0o022)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
