"""Entry for 'Your Fridge Light Saw Everything at 3 A.M.'.

Writes one line (160 characters or fewer), spoken by the fridge light,
to entry.txt in the output directory. Standard library only.
"""

import os
import sys

LINE = (
    "I saw you trim your sister's birthday cake at 3 a.m., mumbling "
    "'just evening the edges'; breakfast blames the cat \u2014 the only "
    "suspect without thumbs or a fork."
)

LIMIT = 160


def check(text):
    if not text.strip():
        raise ValueError("line is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("line contains a control character")
    if len(text) > LIMIT:
        raise ValueError("line is %d characters, limit is %d" % (len(text), LIMIT))
    return text


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
