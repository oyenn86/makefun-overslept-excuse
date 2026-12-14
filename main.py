#!/usr/bin/env python3
"""Overslept excuse entry for make.fun bounty
u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7.

Sealed gate: one line, at most 120 characters, written to
/output/entry.txt with no trailing newline. Stdlib only.
"""
import os

LINE = (
    "I did wake up at seven, then my pillow made me an offer "
    "I couldn't refuse, and the snooze button witnessed it."
)
CAP = 120


def emit(text):
    folder = "/output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


def main():
    assert "\n" not in LINE
    assert 0 < len(LINE) <= CAP, len(LINE)
    emit(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
