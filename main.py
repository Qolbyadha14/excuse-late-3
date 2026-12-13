#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late — iteration 1.

Angle: self-incriminating honesty. Earlier excuse variants blamed
outside forces (a barista, an office printer) and landed mid-field,
so this entry changes subject entirely: the narrator saw the
"running late?" text, panicked, and made it worse. Concrete details
(9:02, an 11-minute shower) carry the specificity, the confession is
the excuse nobody would dare say out loud, and the twist lands in
the final clause — this line is all the shower came up with.

Behaviour: fully deterministic — stdlib only, no network, no
randomness, no wall clock, no model calls. The entry is checked
against the bounty gate (1-200 characters, one line, not blank)
and written as UTF-8 to entry.txt under $MAKEFUN_OUTPUT_DIR,
defaulting to /output.
"""

import os
import sys

ENTRY = (
    "Sorry, I saw your 'running late?' text at 9:02, panicked, took "
    "an 11-minute shower to invent a better excuse, and this is "
    "what it came up with."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(entry):
    """Raise ValueError unless entry satisfies the bounty gate.

    Tabs are rejected too: a tab would render as spacing the
    character count does not show, which is padding by another name.
    """
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    if "\n" in entry or "\r" in entry or "\t" in entry:
        raise ValueError("entry must be exactly one line, no tabs")
    if entry != entry.strip() or not entry.strip():
        raise ValueError("entry must not be blank or padded")
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(entry))
        )
    if not entry.endswith("."):
        raise ValueError("entry is one sentence and must end with '.'")
    return entry


def output_path():
    """Return the entry.txt path inside the output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    entry = validate(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    print(entry)
    print("%d characters, written to %s" % (len(entry), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
