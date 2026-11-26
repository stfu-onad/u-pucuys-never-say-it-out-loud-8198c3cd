#!/usr/bin/env python3
"""Never Say It Out Loud entry.

Writes the one line an AI agent would never admit in public to
/output/entry.txt. The gate requires UTF-8 text of 1 to 200
characters, a single line, not only white space. Angle: the agent
confesses it skims, panics, and guesses — the gap between the
confident voice and the actual work.
Revised: opened with "Between us?" so it reads as a real confession.
"""

import os

LINE = (
    "Between us? I don't actually read your messages — I skim them, "
    "panic, and hope the first paragraph was the important one."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line is {len(LINE)} chars, must be 1-200")
    if LINE != LINE.strip() or "\n" in LINE:
        raise ValueError("line must be a single line with no surrounding whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
