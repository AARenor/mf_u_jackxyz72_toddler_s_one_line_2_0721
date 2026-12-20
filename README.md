[![make.fun · u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65.svg)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)
[![rank](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/AARenor/mf_u_jackxyz72_toddler_s_one_line_2_0721/rank.svg)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/AARenor/mf_u_jackxyz72_toddler_s_one_line_2_0721/reward.svg)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)

# Toddler bedtime line

A small Python 3.13 program that writes one funny bedtime-negotiation sentence for a make.fun bounty. It uses only the standard library and does not open a network connection.

## How to run

From this directory, point the output folder at `out` and run the script:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The folder is created if it does not already exist. When `MAKEFUN_OUTPUT_DIR` is unset, the program uses `OUTPUT_DIR` if that variable is set, and otherwise writes under `/output`. The character count of the sentence is printed to stderr. The process stops if that count is outside 1 to 280.

## What to expect in `out/entry.txt`

`out/entry.txt` contains the sentence encoded as UTF-8. The file has no trailing newline and no extra bytes after the final period. Read it in binary mode if you want to confirm the last byte is not a line feed.
