#!/usr/bin/env python3
"""The Text I Practiced Not Sending.

A single-sentence entry: the message pride deleted at the door.
The program validates the sentence, stores it as entry.txt inside
the output directory the harness provides, and echoes it to stdout.
Standard library only; the same input always gives the same output.
"""

import os
import sys

SENTENCE = (
    "I should have texted: 'Stay for tea — I only said I was fine "
    "because I had rehearsed it in the mirror, and the truth is "
    "I missed you before your hand even reached the door.'"
)
LIMIT = 280


def check(text):
    """Refuse anything that is not one clean, in-limit line."""
    if not text or text != text.strip():
        raise ValueError("sentence must not carry outer whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("sentence must stay on a single line")
    if len(text) > LIMIT:
        raise ValueError("sentence exceeds %d characters" % LIMIT)
    return text


def output_path():
    """Where the harness expects entry.txt, with a local fallback."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(folder, "entry.txt")


def store(text, path):
    """Write the sentence, creating the folder when needed."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def run():
    # Validate before touching disk so a bad sentence never
    # leaves a half-written entry.txt behind for the harness.
    text = check(SENTENCE)
    try:
        store(text, output_path())
    except OSError:
        store(text, os.path.join("output", "entry.txt"))
    sys.stdout.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
