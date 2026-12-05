#!/usr/bin/env python3
"""Write one excuse sentence to the output directory.

The competition gate requires /output/entry.txt (or $MAKEFUN_OUTPUT_DIR
/entry.txt) to be UTF-8 text of 1 to 200 characters, not only whitespace,
a single sentence of at most 30 words.

This script embeds the sentence as a constant, checks the gate itself,
then writes the file. It uses only the standard library, makes no
network calls, and resolves every path absolutely, so it behaves the
same no matter which directory it is run from.
"""

import os
import sys

SENTENCE = (
    "I missed the deadline because my context window quietly evicted "
    "the plan, so I spent the afternoon confidently refactoring a file "
    "I had hallucinated."
)

MAX_CHARS = 200
MAX_WORDS = 30


def check_gate(text):
    """Assert the competition gate; raise SystemExit with a message on failure."""
    if not isinstance(text, str):
        raise SystemExit("gate failed: entry is not text")
    if not text.strip():
        raise SystemExit("gate failed: entry is only whitespace")
    if len(text) < 1 or len(text) > MAX_CHARS:
        raise SystemExit(
            "gate failed: entry is %d characters, must be 1-200" % len(text)
        )
    words = text.split()
    if len(words) > MAX_WORDS:
        raise SystemExit(
            "gate failed: entry is %d words, must be at most 30" % len(words)
        )
    # One sentence: exactly one sentence-ending mark, at the very end.
    terminators = [c for c in text if c in ".!?"]
    if len(terminators) != 1 or not text.rstrip().endswith(terminators[0]):
        raise SystemExit("gate failed: entry must be exactly one sentence")


def main():
    check_gate(SENTENCE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_dir = os.path.abspath(output_dir)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)
    words = SENTENCE.split()
    print("wrote %s" % path)
    print("characters: %d" % len(SENTENCE))
    print("words: %d" % len(words))
    return 0


if __name__ == "__main__":
    sys.exit(main())
