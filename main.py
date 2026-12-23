#!/usr/bin/env python3
"""Write a reusable two-line image prompt entry.

Line 1 is a prompt template that works for many subjects.
Line 2 names the one concrete visual detail the prompt forces.
The whole entry (both lines plus the newline between them) must
be 1-140 characters.
"""

import os
import sys

LINE_1 = (
    "Any subject, plain daylight, eye-level, plain background, "
    "chipped enamel mug beside it in focus, no text"
)
LINE_2 = "chipped enamel mug"

BANNED_WORDS = {
    "stunning",
    "beautiful",
    "realistic",
    "8k",
    "masterpiece",
    "gorgeous",
    "breathtaking",
    "ultra-detailed",
    "photorealistic",
}


def validate(line_1, line_2):
    """Raise ValueError with a specific reason if the entry breaks a rule."""
    lines = [line_1, line_2]
    total = len(line_1) + 1 + len(line_2)  # +1 for the newline
    if not 1 <= total <= 140:
        raise ValueError(f"total length {total} is outside 1-140 characters")
    for line in lines:
        if not line:
            raise ValueError("each line must be non-empty")
        if line != line.strip():
            raise ValueError("lines must not have leading/trailing whitespace")
        if not line.isascii():
            raise ValueError("lines must be plain ASCII")
        lowered = line.lower()
        for word in BANNED_WORDS:
            if word in lowered:
                raise ValueError(f"banned generic word present: {word}")
        if "  " in line or "\t" in line or "\n" in line or "\r" in line:
            raise ValueError("lines must use single spaces and no control characters")
    # The detail named on line 2 must be the detail the prompt on
    # line 1 actually forces, word for word.
    if line_2 not in line_1:
        raise ValueError("line 2 detail must appear verbatim in line 1")


def main():
    validate(LINE_1, LINE_2)
    text = LINE_1 + "\n" + LINE_2
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="ascii", newline="\n") as fh:
        fh.write(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
