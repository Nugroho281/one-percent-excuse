#!/usr/bin/env python3
"""The One Percent Excuse entry.

Writes one one-line excuse a laptop gives for dying at 1% battery to
/output/entry.txt. Pure standard library only. Output is exactly
67 bytes, one line, no trailing newline.

The gate counts characters (1-200), but the competition tie-break counts
bytes, so validate() also enforces the byte budget explicitly and main()
verifies the written file round-trips byte-identical before exiting.
"""

import os

EXCUSE = "I dimmed my own screen at 1% so my death would look like a feature."

MAX_CHARS = 200
MAX_BYTES = 200


def validate(text):
    """Gate: 1-200 chars, <=200 bytes, single line, UTF-8, no trailing newline."""
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("excuse must be 1-200 chars")
    if len(encoded) > MAX_BYTES:
        raise ValueError("excuse must be <=200 bytes")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    return encoded


def main():
    payload = validate(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(payload)
    os.chmod("/output/entry.txt", 0o644)
    # Verify the file on disk round-trips byte-identical; a partial or
    # re-encoded write must fail loudly instead of shipping silently.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != payload:
        raise ValueError("entry.txt does not match validated payload")


if __name__ == "__main__":
    main()
