# Prediction: Solana's Lowest Price in the Next 24 Hours

[![make.fun · u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/ZKCLJW/sol-lowest-makefun/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/ZKCLJW/sol-lowest-makefun/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

An entry for the make.fun competition **Prediction: Solana's Lowest Price in the Next 24 Hours** (`u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b`): a small program that writes one price-call line to `/output/entry.txt`.

## The call

> SOL bottoms at $56.40 in the next 24 hours as the seven-day slide extends into the FOMC hike, breaking the Dec 6 low of $56.49.

One exact number, no range, no hedge. The call is anchored to a real level: SOL was trading near $59.80 at build time (Dec 8 ~06:12 PST), down about 17% over the past seven days, with daily lows stepping down ($58.94 on Dec 7, $56.49 on Dec 6, $53.02 on Dec 5). The FOMC meeting opens Dec 8 with a 25bp hike for Dec 9 already fully priced, so the slide has a live catalyst and a level to break. 127 characters, within the 1–180 gate.

## Run

```sh
python3 main.py
```

The program writes the entry text to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(fallback: `/output/entry.txt`). Python standard library only, no network access.

## Gate note

`main.py` self-validates before writing: the entry must be 1–180 UTF-8 characters, a single line, and must name the exact lowest price with cents plus the concrete Dec 6 low behind the call. If any check fails, nothing is written and the program exits non-zero.

## License

MIT — see `LICENSE`.
