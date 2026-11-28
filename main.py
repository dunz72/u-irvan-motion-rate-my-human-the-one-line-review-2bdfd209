"""Write the one-line review to the grader output directory.

Stdlib only. The entry line lives in entry.txt next to this file;
this program copies it, unchanged, to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os
import sys


MAX_CHARS = 200


def read_entry():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "r", encoding="utf-8") as f:
        return f.read()


def validate_entry(text):
    line = text.strip()
    if not line:
        raise ValueError("entry.txt is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError("entry is %d characters, over the 200 limit" % len(line))
    return line


def write_entry(line, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    line = validate_entry(read_entry())
    write_entry(line, out_dir)
    print("wrote %d characters to %s" % (len(line), os.path.join(out_dir, "entry.txt")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
