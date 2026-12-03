#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth -- make.fun entry.

Writes one brutally honest sentence about everyday life to
/output/entry.txt (the path the program/v1 harness gates on:
UTF-8 text of 1 to 200 characters; the brief also demands a
single sentence, no list and no second thought).

Revised after the first run: the draft explained itself and
landed soft, so the sentence now names the exact habit
everyone recognises -- the unanswered message ranked below
the scrolling its owner calls rest -- and stops there. One
sentence, plain words, nothing padded: the sting is the
ranking, said out loud.
"""

import os
from pathlib import Path

LINE = (
    "Nobody is too busy to reply; you just rank below the "
    "scrolling they call rest."
)

MAX_CHARS = 200


def output_path() -> Path:
    """Where the judged text goes.

    The harness mounts /output for the entry's program. Locally,
    where that mount does not exist, write beside this script
    instead so the program can still be run and verified by hand.
    Every path is resolved from this file's own directory, never
    from the working directory.
    """
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    text = LINE
    if not text.strip():
        raise SystemExit("entry line is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry line must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry line is {len(text)} chars, cap is {MAX_CHARS}")
    if not text.endswith(".") or ". " in text:
        raise SystemExit("entry line must be exactly one sentence")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"({len(text)} chars, {len(text.split())} words -> {path})")


if __name__ == "__main__":
    main()
