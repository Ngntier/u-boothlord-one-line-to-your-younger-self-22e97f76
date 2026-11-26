#!/usr/bin/env python3
"""One Line to Your Younger Self -- make.fun entry.

Writes one line of advice to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt): the single line this person's older
self would send back to their younger self, if one line were all
they got. No explanation, no context, no second sentence.

Deterministic, stdlib only, no network, no randomness, reads nothing
outside this repository.
"""

import os

# The entry. The boy Mum warned about, and the shoes she made you buy:
# two specifics only this older self could name, and the turn is that
# the shoes -- the practical thing, the thing bought under protest --
# outlast the heartbreak. "And so will you" lands the line in one
# breath: it stings a little, and it is warm rather than sentimental.
LINE = (
    "The boy Mum warned you about will break your heart twice; "
    "the shoes she made you buy will outlast him, and so will you."
)

MAX_CHARS = 200


def find_control_chars(text):
    """Return every character in text that the gate would reject.

    A control character is any code point below 0x20 or DEL (0x7F).
    Newlines and carriage returns are control characters too, so a
    single-line check rides on this helper as well: callers treat a
    "\n" or "\r" hit as a line break rather than a stray byte.
    """
    return [c for c in text if ord(c) < 0x20 or ord(c) == 0x7F]


def validate(text):
    """Fail loudly if the entry breaks the gate or the judge brief.

    Checks, in gate order: non-empty and not only whitespace, valid
    UTF-8, at most MAX_CHARS characters, exactly one line, and free
    of control characters. Returns the entry's UTF-8 bytes so the
    caller can prove the written file matches them byte for byte.
    """
    if not text or not text.strip():
        raise SystemExit("entry must not be empty or only whitespace")
    raw = text.encode("utf-8")  # must be valid UTF-8
    if len(text) > MAX_CHARS:
        raise SystemExit(
            "entry is %d chars, over the %d limit" % (len(text), MAX_CHARS)
        )
    bad = find_control_chars(text)
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if bad:
        raise SystemExit(
            "entry contains control character(s): %s"
            % [hex(ord(c)) for c in bad]
        )
    return raw


def main():
    raw = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the line, no trailing newline: the file is the
    # entry and nothing else.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read the file back and confirm its bytes are exactly the line's
    # UTF-8 encoding; fail loudly on any mismatch.
    with open(path, "rb") as f:
        written = f.read()
    if written != raw:
        raise SystemExit("entry.txt round-trip mismatch")
    print("wrote %s (%d chars)" % (path, len(LINE)))


if __name__ == "__main__":
    main()
