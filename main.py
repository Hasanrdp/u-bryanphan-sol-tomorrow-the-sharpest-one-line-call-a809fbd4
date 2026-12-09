#!/usr/bin/env python3
"""SOL Tomorrow: write the one-line price call to /output/entry.txt.

Stdlib only. The output is a single line with no trailing newline,
identical on every run.
"""

import hashlib
import os

OUT_DIR = "/output"
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")

PIN_SHA256 = "205cd7b3071116f942bd2b7142d15e82ee6c83b6947d4ce1cb36e8d2016ef839"

HEADLINE = "SOL closes tomorrow at $59.20:"
BODY = (
    "buyers of the 5% bounce to $63.27 sell the CPI news, "
    "the cooler print already priced in, "
    "and their selling drags SOL below $60."
)

TEXT = HEADLINE + " " + BODY


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    for name in os.listdir(OUT_DIR):
        path = os.path.join(OUT_DIR, name)
        if os.path.isfile(path):
            os.remove(path)
    data = TEXT.encode("utf-8")
    digest = hashlib.sha256(data).hexdigest()
    assert len(TEXT) == 158, "char count moved: %d" % len(TEXT)
    assert len(data) == 158, "byte count moved: %d" % len(data)
    assert digest == PIN_SHA256, "hash moved: %s" % digest
    with open(OUT_FILE, "wb") as fh:
        fh.write(data)
    print("wrote %s: %d chars, %d bytes, sha256 %s"
          % (OUT_FILE, len(TEXT), len(data), digest))


if __name__ == "__main__":
    main()
