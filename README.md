# BTC Tomorrow: Sharpest Price Call Wins

Entry for make.fun competition
`u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94` ($2 prize,
deadline 07:00 WIB 9 Dec 2026).

## What it does

`main.py` is a small deterministic program (no network, no randomness)
that writes a two-sentence BTC call for tomorrow, 9 Dec 2026, to
`/output/entry.txt`:

> Tomorrow BTC rallies to $50,000 as Wednesday's fully priced 25bp Fed
> hike clears the event risk hanging over the oversold bounce from
> Saturday's $40,875 low. Invalid if BTC trades below $45,000 — a break
> of the rebound's base kills the thesis.

## The call, grounded

- BTC ~$47,800 on 8 Dec 2026 (CoinGecko), rebounding from Saturday's
  ~$40,875 low after a quantum-computing scare and ~$4B of liquidations.
- FOMC decision Wednesday 9 Dec 2026, 19:00 UTC: a 25bp hike to
  4.00–4.25% is almost fully priced; the dot plot and Chair Warsh's
  19:30 UTC press conference carry the surprise. US CPI follows
  Thursday 10 Dec, 13:30 UTC.
- $50,000 is the round-number resistance / bullish trigger; $45,000 is
  the round-number support under the rebound.

One direction (up to $50,000), one catalyst (the priced-in Fed hike
clearing event risk), one exact invalidation (BTC below $45,000).

## Run

```sh
python3 main.py        # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

## Verify

```sh
python3 main.py && sha256sum /output/entry.txt
python3 main.py && sha256sum /output/entry.txt   # byte-identical across runs
```
