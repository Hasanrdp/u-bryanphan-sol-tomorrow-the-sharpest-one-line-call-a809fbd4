# SOL Tomorrow: The Sharpest One-Line Call

A small program that writes exactly one sentence: an exact SOL/USD
price call for tomorrow (10 Dec 2026) plus the single catalyst behind
it. The call fades the bounce — SOL ran about 5% on 9 Dec to a $63.27
high, and the buyers behind that bounce sell the CPI news tomorrow,
because the cooler November CPI print (due 8:30 ET) is already priced
in; their selling drags SOL back below $60.

Entry line (158 bytes):

```
SOL closes tomorrow at $59.20: buyers of the 5% bounce to $63.27 sell the CPI news, the cooler print already priced in, and their selling drags SOL below $60.
```

The program writes it to `/output/entry.txt` with no trailing
newline, deterministically, using only the Python standard library.
Before writing, it verifies the line against its pinned byte count
(158) and SHA-256, and against the 1–160 character gate.

## Badges

[![make.fun](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![rank](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/Hasanrdp/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/rank.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![reward](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/Hasanrdp/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/reward.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).

## License

MIT — see LICENSE.
