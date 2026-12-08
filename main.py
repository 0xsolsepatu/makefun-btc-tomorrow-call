#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Emits one deterministic two-sentence BTC call for tomorrow (9 Dec 2026)
to /output/entry.txt. No network, no randomness, no environment input:
the call is authored from market facts verified on 8 Dec 2026 and baked
into this program, so every run produces byte-identical output.

Grounded facts (verified 8 Dec 2026, before authoring):
- BTC $46,994 (CoinGecko simple price, 8 Dec 2026 ~01:21 UTC; 5-min
  chart $46,974 at 01:20 UTC), rebounding from Saturday's $40,833
  low (Finnhub daily low $40,832.87; Kraken $40,702.60 and Coinbase
  $40,810.66 printed lower the same day) after a quantum-computing
  scare and $7B+ of liquidations on Dec 4-5.
- FOMC decision Wednesday 9 Dec 2026, 19:00 UTC: a 25bp hike to
  4.00-4.25% is ~97% priced (CME FedWatch: 97.8% on 25 Nov, 96.6-96.9%
  on 4 Dec, 95.6% on 5 Dec 2026); a hike priced that high is a
  confirmation, not a catalyst. The dot plot and Chair Warsh's 19:30
  UTC press conference carry the surprise; over 40% favoured a 50bp
  move.
- US CPI follows Thursday 10 Dec, 13:30 UTC.
- Key levels: $50,000 is the round-number resistance / bullish
  trigger; $45,000 is the call's chosen invalidation level, not a
  proven support base.

The call commits to one direction (up, to $50,000), one catalyst
(Wednesday's as-expected FOMC decision clearing event risk -- a
judgment, since a ~97%-priced hike proves nothing about direction),
and one exact invalidation (BTC below $45,000).
"""

import os
import sys

CALL = (
    "My call: BTC pushes to $50,000 after Wednesday's FOMC \u2014 the "
    "25bp hike is ~97% priced, so it is a confirmation, not a catalyst; "
    "an as-expected decision clears the event overhang on the bounce "
    "from Saturday's $40,833 low, unless the dot plot or Warsh's "
    "presser turns hawkish. "
    "Invalid if BTC trades below $45,000 \u2014 losing that level breaks "
    "the bounce's structure."
)


def main() -> int:
    text = CALL
    # Sanity gate before writing: entry must be 1-400 UTF-8 chars, non-blank,
    # and contain at least two sentence-ending periods.
    encoded = text.encode("utf-8")
    if not (1 <= len(text) <= 400):
        print(f"entry length {len(text)} outside 1-400", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    if text.count(".") < 2:
        print("entry is not two sentences", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {len(encoded)} bytes to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
