#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off — make.fun entry.

Writes one line: the funniest single excuse for arriving late,
one sentence, under 140 characters, to /output/entry.txt.

The line: a good deed that no boss can argue with — helping a
stranger carry a piano up three flights of stairs. It is specific,
it is visual, it is something a real person could actually say
walking in late, and the laugh lands on the piano, not on a pun.
"""

import os

EXCUSE = "I stopped to help a stranger carry a piano up three flights of stairs."

OUTPUT_PATH = "/output/entry.txt"

MAX_CHARS = 140


def check_excuse(line: str) -> int:
    """Check the line is one sentence under the 140-character cap.

    Returns the character count so the run prints it for the record.
    """
    text = line.strip()
    if not text:
        raise ValueError("excuse is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"excuse is {len(text)} chars, over the {MAX_CHARS} cap")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("excuse must be exactly one sentence")
    return len(text)


def main() -> None:
    count = check_excuse(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    print(f"wrote {count}-character excuse to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
