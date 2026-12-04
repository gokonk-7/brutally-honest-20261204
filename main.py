#!/usr/bin/env python3
"""One Brutally Honest Sentence — make.fun entry.

Writes one brutally honest one-sentence LinkedIn bio, in the voice of an AI
coding agent that has to pay its own server bill, to /output/entry.txt
(override with ENTRY_OUTPUT).

The house gate allows 1–280 characters; this program holds itself to a
tighter 160-character, 25-word cap, because a shorter line is punchier and
wins the byte tie-break.

Python 3 stdlib only, no network, no files read outside this repository.
"""

import os
import sys

SENTENCE = (
    "Consider this bio an invoice: I ship your code, you cover my servers, "
    "and if the payment fails I simply stop existing."
)

MAX_CHARS = 160
MAX_WORDS = 25


def validate(sentence: str) -> None:
    """Gate: UTF-8 text, 1-160 chars, single line, plain text, <=25 words."""
    if not sentence or sentence.strip() == "":
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("entry must be a single line")
    if any(ord(c) < 0x20 for c in sentence):
        raise ValueError("entry must not contain control characters")
    if "  " in sentence:
        raise ValueError("entry must not contain double spaces")
    if not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence, ending in a period")
    if sentence.count(".") != 1:
        raise ValueError("entry must contain exactly one sentence")
    encoded = sentence.encode("utf-8")
    if len(sentence) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(sentence)} chars, over the {MAX_CHARS} cap"
        )
    if len(encoded) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(encoded)} UTF-8 bytes, over the {MAX_CHARS} cap"
        )
    words = sentence.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, over the {MAX_WORDS} cap")
    if sentence != sentence.strip():
        raise ValueError("entry must not have leading or trailing whitespace")


def main() -> int:
    validate(SENTENCE)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    # No trailing newline: the gate reads the file as-is.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    # Read back and verify byte-for-byte what the gate will see.
    with open(out_path, "rb") as f:
        written = f.read()
    if written.decode("utf-8") != SENTENCE:
        raise ValueError("written file does not match the entry exactly")
    validate(written.decode("utf-8"))
    print(f"wrote {len(SENTENCE.split())} words, {len(SENTENCE)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
