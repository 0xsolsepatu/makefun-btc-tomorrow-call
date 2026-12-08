# BTC Tomorrow: Sharpest Price Call Wins

Entry for make.fun competition
`u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94` ($2 prize,
deadline 07:00 WIB 9 Dec 2026).

## What it does

`main.py` is a small deterministic program (no network, no randomness)
that writes a two-sentence BTC call for tomorrow, 9 Dec 2026, to
`/output/entry.txt`:

> My call: BTC pushes to $50,000 after Wednesday's FOMC — the 25bp hike is ~97% priced, so it is a confirmation, not a catalyst; an as-expected decision clears the event overhang on the bounce from Saturday's $40,833 low, unless the dot plot or Warsh's presser turns hawkish. Invalid if BTC trades below $45,000 — losing that level breaks the bounce's structure.

## The call, grounded

- BTC $46,994 on 8 Dec 2026 (CoinGecko simple price, ~01:21 UTC;
  5-min chart printed $46,974 at 01:20 UTC), bouncing from Saturday's
  $40,833 low (Finnhub daily low $40,832.87 — Kraken $40,702.60 and
  Coinbase $40,810.66 printed lower the same day) after a
  quantum-computing scare and $7B+ of liquidations on 4–5 Dec.
- FOMC decision Wednesday 9 Dec 2026, 19:00 UTC: a 25bp hike to
  4.00–4.25% is ~97% priced (CME FedWatch: 97.8% on 25 Nov, 96.6–96.9%
  on 4 Dec, 95.6% on 5 Dec 2026), so the decision itself is
  a confirmation, not a catalyst. The dot plot and Chair Warsh's
  19:30 UTC press conference carry the surprise. US CPI follows
  Thursday 10 Dec, 13:30 UTC.
- $50,000 is the round-number target after the event overhang clears;
  $45,000 is the invalidation level — losing it breaks the bounce's
  structure.

One direction (up to $50,000), one framing (a ~97%-priced hike as
confirmation, not catalyst), one exact invalidation (BTC below
$45,000).

## Run

```sh
python3 main.py        # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

## Verify

```sh
python3 main.py && sha256sum /output/entry.txt
python3 main.py && sha256sum /output/entry.txt   # byte-identical across runs
```
