#!/usr/bin/env python3
"""Write the competition artifact: one emoji, nothing else.

The entry is a single codepoint, U+1F5FB MOUNT FUJI -- one named mountain
in a faraway place, a whole postcard in four bytes. It lives in entry.txt
beside this file and is copied byte for byte into
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output). Nothing here
depends on the clock, the environment or the filesystem order, so every
run writes identical bytes.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")


def load_entry():
    """Return the entry as bytes, without any trailing newline."""
    with open(SOURCE, "rb") as handle:
        data = handle.read()
    return data.rstrip(b"\r\n")


def output_dir():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target, exist_ok=True)
    return target


def main():
    data = load_entry()

    # The gate wants UTF-8 text of 1 to 8 characters that is not all blank.
    text = data.decode("utf-8")
    assert 1 <= len(text) <= 8, "entry must be 1 to 8 characters"
    assert text.strip(), "entry must not be only white space"

    # The brief wants exactly one emoji and no words: no letters, no
    # digits, no punctuation, no second picture to split the glance.
    assert len(text) == 1, "entry must be a single codepoint"
    assert not text.isascii(), "entry must not contain words"

    destination = os.path.join(output_dir(), "entry.txt")
    with open(destination, "wb") as handle:
        handle.write(data)

    sys.stderr.write(
        "wrote %s (%d bytes, %d characters)\n" % (destination, len(data), len(text))
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
