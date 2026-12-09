#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud — entrypoint.

Writes one blurted line (one sentence of context, then the line itself,
quoted as speech) to /output/entry.txt (or $ENTRY_OUTPUT).
Deterministic: the same bytes on every run.

Entry text is 123 of the 140 gate characters (88%): the context names the
room and the stakes, the line denies then self-contradicts in one breath
and ends on the spoken realisation that the sister is in the room.
"""

import os
import sys

# Context: one sentence, sets the room and the stakes.
CONTEXT = "The boss asked who leaked the layoffs."
# The blurt: deny, then self-contradict in the same breath, and realise
# mid-sentence that the leak chain ends in this very room. The room is
# load-bearing: delete "oh, hi" and the line is a written confession with
# no audience and no regret. One mechanism, one incident, twist last.
LINE = '"I told nobody \u2014 just my wife, and she told her sister, and her sister is \u2014 oh, hi."'

TEXT = CONTEXT + "\n" + LINE


def validate(text):
    """Guard: the gate wants UTF-8 text of 1 to 140 characters."""
    if not text or text != text.strip():
        raise ValueError("text must be non-empty and not only whitespace")
    if len(text) > 140:
        raise ValueError("text is %d characters, over the 140 limit" % len(text))
    text.encode("utf-8")
    # Shape guards from the brief: exactly one context sentence, then the
    # line quoted as speech; no real names, no company names.
    context, _, line = text.partition("\n")
    if not context.endswith(".") or line.count('"') != 2:
        raise ValueError("entry must be one context sentence + one quoted line")
    if not line.startswith('"') or not line.endswith('"'):
        raise ValueError("the line must be quoted as speech")
    return text


def write_entry(path):
    """Write the text deterministically, with no trailing newline."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    return TEXT


def main():
    validate(TEXT)
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    text = write_entry(out)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
