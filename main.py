"""One-line entry for 'The Moon Gets One Star' (make.fun).

Writes the entry text to the output directory as entry.txt with no
trailing newline.
"""

import os

ENTRY_TEXT = "One star. Woke me up at 3am just to sit there glowing like it pays rent."
ENTRY_FILENAME = "entry.txt"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, ENTRY_FILENAME)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
