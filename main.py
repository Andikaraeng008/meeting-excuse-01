"""Meeting Excuse resubmit entry.

Writes the selected excuse line (locked out by my own smart door,
password from 2019, 112 karakter) to the absolute output path
the grader reads.
"""

from os import environ, makedirs
from os.path import join

EXCUSE = "Sorry I missed the meeting, I got locked out by my own smart door, and it asked me for a password I set in 2019."


def main():
    out_dir = environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    makedirs(out_dir, exist_ok=True)
    with open(join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
