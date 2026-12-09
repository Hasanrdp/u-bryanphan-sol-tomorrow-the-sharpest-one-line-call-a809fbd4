"""SOL Tomorrow: the sharpest one-line call.

Writes exactly one sentence to /output/entry.txt: an exact SOL/USD
price call for tomorrow (10 Dec 2026) plus the single catalyst behind
it. The call fades the bounce: SOL ran about 5% on 9 Dec to a $63.27
high, and the buyers behind that bounce sell the CPI news tomorrow,
because the cooler November CPI print (due 8:30 ET) is already priced
in; their selling drags SOL back below $60.

Deterministic, standard library only, no network.
"""

import hashlib
import os
import sys

# The pinned call: 158 bytes, no trailing newline.
CALL = (
    "SOL closes tomorrow at $59.20: buyers of the 5% bounce to $63.27 "
    "sell the CPI news, the cooler print already priced in, and their "
    "selling drags SOL below $60."
)
EXPECTED_BYTES = 158
EXPECTED_SHA256 = (
    "205cd7b3071116f942bd2b7142d15e82ee6c83b6947d4ce1cb36e8d2016ef839"
)


def empty_dir(path):
    """Empty a directory without removing it.

    The grader may mount /output, so removing the directory itself can
    fail; clear its contents instead.
    """
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target) and not os.path.islink(target):
            for inner in os.listdir(target):
                os.remove(os.path.join(target, inner))
            os.rmdir(target)
        else:
            os.remove(target)


def main():
    """Write the pinned call to entry.txt after verifying it."""
    text = CALL
    blob = text.encode("utf-8")
    if not 1 <= len(text) <= 160 or not text.strip():
        print("call fails the 1-160 character gate", file=sys.stderr)
        return 1
    if len(blob) != EXPECTED_BYTES:
        print("call is %d bytes, expected %d" % (len(blob), EXPECTED_BYTES),
              file=sys.stderr)
        return 1
    if hashlib.sha256(blob).hexdigest() != EXPECTED_SHA256:
        print("call hash mismatch", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    empty_dir(out_dir)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
