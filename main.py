#!/usr/bin/env python3
"""Bitcoin price forecast for the close of Saturday 6 December 2026.

Entry for the make.fun bounty "Bitcoin Prediction Price Tomorrow"
(https://make.fun/c/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe).

Grounding (fetched live in the build session, 2026-12-03 21:28 UTC):
- BTC spot: $54,307 (CoinGecko).
- 3 Dec 2026: BTC crashed ~13.7% to an intraday low near $50,700, its
  biggest one-day drop since the FTX collapse, after the NSA/CISA
  post-quantum cryptography warning of 2 Dec.
- $1.79B of leveraged crypto positions were liquidated in 24h.
- US spot BTC ETFs took in $190.2M on 3 Dec, ending a 10-session,
  $4.18B outflow streak.
- The $60,000 support broke and is now resistance; the $57,000-$58,000
  zone is the first failed-recovery area above the current price.

The call: after a capitulation day flushes leveraged longs and ETF
flows turn positive, the forced selling is spent and price retraces
part of the $58,900 -> $50,700 drop toward the broken $57,000-$58,000
resistance, stalling just under it by Saturday's close.
"""

import os

FORECAST = (
    "Bitcoin closes Sat 6 Dec at $56,400. The Dec 3 crash to $50,700 "
    "flushed $1.79B of longs and ETF flows flipped to +$190M, ending "
    "10 days of $4.18B outflows \u2014 forced selling is done, so BTC "
    "retraces to the $57,000\u2013$58,000 resistance and stalls under it. "
    "Wrong below $52,000."
)


def main() -> None:
    text = FORECAST.strip()
    # Competition gate: UTF-8 text, 1-280 characters, not only whitespace.
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")

    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)

    # Verify what was written.
    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    assert written == text, "verification failed: /output/entry.txt mismatch"
    print(f"Wrote {len(written)} chars to {out_path}:")
    print(written)


if __name__ == "__main__":
    main()
