#!/usr/bin/env python3
"""My mom's most repeated line, written to a text file.

Every school night, the same audit at the sink: the lunch box, its
blue lid, the spoon. She counts her Tupperware the way other people
count money, and one missing piece means tomorrow's lunch gets
wrapped in a banana leaf.
"""

import os
import sys

LINE = "Kotak bekalnya mana? Tutup birunya mana? Sendoknya mana? Ibu hitung tiap malam ya, Tupperware Ibu kurang satu saja, besok bekalmu Ibu bungkus daun pisang!"


def check(text):
    """Reject anything outside the gate: 1-200 chars, one line."""
    if text != text.strip() or not text:
        raise ValueError("line is empty or padded with whitespace")
    if len(text) > 200:
        raise ValueError("line is %d chars; the limit is 200" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("line has to fit on a single line")
    if any(ord(char) < 32 for char in text):
        raise ValueError("line carries a control character")
    text.encode("utf-8")
    return text


def save(text):
    folder = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(folder, exist_ok=True)
        target = os.path.join(folder, "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        target = os.path.join(os.getcwd(), "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    return target


def run():
    line = check(LINE)
    path = save(line)
    print("entry ready: %d chars at %s" % (len(line), path))
    return 0


if __name__ == "__main__":
    sys.exit(run())
