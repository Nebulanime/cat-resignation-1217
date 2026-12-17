"""Write the free-bounty entry to /output/entry.txt.

Standard library only, deterministic, no network, no randomness. The entry
text below is the submission verbatim: 88 characters, 17 words, one line.
"""

import os

# The resignation letter, kept as a single string literal byte-identical to
# the submitted one-line entry.
ENTRY = "Dear Human, I quit: you opened a can not for me. Trust, once broken, cannot be resealed."

MAX_CHARS = 200
MAX_WORDS = 25
OUTPUT_PATH = "/output/entry.txt"
OUTPUT_DIR = os.path.dirname(OUTPUT_PATH)


def validate(text):
    """Enforce the bounty format rules before anything is written."""
    if not text:
        raise ValueError("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % MAX_CHARS)
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text.split()) > MAX_WORDS:
        raise ValueError("entry exceeds %d words" % MAX_WORDS)


def main():
    validate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # newline="" keeps the payload exact: no trailing newline is added.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
