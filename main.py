#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Emits one deterministic two-sentence BTC call for tomorrow (9 Dec 2026)
to /output/entry.txt. No network, no randomness, no environment input:
the call is authored from market facts verified on 8 Dec 2026 and baked
into this program, so every run produces byte-identical output.

Grounded facts (verified 8 Dec 2026, before authoring):
- BTC ~$47,800 (CoinGecko, 8 Dec 2026), rebounding from Saturday's
  ~$40,875 low after a quantum-computing scare and ~$4B of liquidations.
- FOMC decision Wednesday 9 Dec 2026, 19:00 UTC: a 25bp hike to
  4.00-4.25% is almost fully priced; the dot plot and Chair Warsh's
  19:30 UTC press conference carry the surprise.
- US CPI follows Thursday 10 Dec, 13:30 UTC.
- Key levels: $50,000 is the round-number resistance / bullish trigger;
  $45,000 is the round-number support under the rebound.

The call commits to one direction (up, to $50,000), one catalyst
(Wednesday's fully priced 25bp Fed hike clearing event risk), and one
exact invalidation (BTC below $45,000).
"""

import os
import sys

CALL = (
    "Tomorrow BTC rallies to $50,000 as Wednesday's fully priced 25bp Fed "
    "hike clears the event risk hanging over the oversold bounce from "
    "Saturday's $40,875 low. "
    "Invalid if BTC trades below $45,000 \u2014 a break of the rebound's "
    "base kills the thesis."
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
