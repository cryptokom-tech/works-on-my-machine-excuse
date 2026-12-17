#!/usr/bin/env python3
"""Write the funniest one-line AI excuse to /output/entry.txt.

Entry for make.fun bounty u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8
("Works on My Machine: The Funniest One-Line AI Excuse"). One short text,
one sentence, no network, no input files: the line is baked in, so both
grader runs produce byte-identical output.
"""
import os

LINE = "I wrote 'works on my machine' because the code and my laptop have an understanding, and I am not part of it."
# Gate: /output/entry.txt must be UTF-8 text of 1-280 chars, not only
# whitespace. This line is 108 chars, one sentence, no trailing newline.
OUTPUT = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
