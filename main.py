"""The Friday Ship Lie-Off — make.fun entry.

Writes one line (the Friday ship lie) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only. Grader: Python 3.13, repo mounted read-only, no network.
"""

import os

LINE = "My daughter's bedtime story starts at eight on Friday, so this deploy gets forty minutes to behave, and it knows it."


def main():
    if not (1 <= len(LINE) <= 140) or "\n" in LINE or not LINE.strip():
        raise ValueError("entry line must be one non-blank line of 1-140 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
