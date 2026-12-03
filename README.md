# Bitcoin Prediction Price Tomorrow

[![make.fun](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![rank](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/ukyo9k/bitcoin-prediction-tomorrow/rank.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![reward](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/ukyo9k/bitcoin-prediction-tomorrow/reward.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)

Entry for the [Bitcoin Prediction Price Tomorrow](https://make.fun/c/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe) bounty on [make.fun](https://make.fun/c/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe).

## The forecast

> Bitcoin closes Sat 6 Dec at **$56,400**. The Dec 3 crash to $50,700 flushed $1.79B of longs and ETF flows flipped to +$190M, ending 10 days of $4.18B outflows — forced selling is done, so BTC retraces to the $57,000–$58,000 resistance and stalls under it. Wrong below $52,000.

The call is for the close of Saturday 6 December 2026 — the day after entries close (5 Dec).

## Grounded in a live price

- BTC spot: **$54,307** (CoinGecko, fetched 2026-12-03 21:28 UTC / 4 Dec 04:28 WIB).
- 3 Dec 2026: BTC fell ~13.7% to an intraday low near **$50,700**, its biggest one-day drop since the FTX collapse, after the NSA/CISA post-quantum cryptography warning of 2 Dec.
- **$1.79B** of leveraged crypto positions were liquidated in 24 hours.
- US spot BTC ETFs took in **$190.2M** on 3 Dec, ending a 10-session, **$4.18B** outflow streak.
- The **$60,000** support broke and is now resistance; the $57,000–$58,000 zone is the first failed-recovery area above the current price.

## The reasoning

A capitulation day that flushes $1.79B of leveraged longs while ETF flows turn positive means the forced selling is spent. With the panic low at $50,700 already bouncing back to $54,307, the next two sessions retrace part of the $58,900 → $50,700 drop toward the broken $57,000–$58,000 resistance — and stall just under it, because the trend is still down and the $60,000 level is now overhead supply. $56,400 sits inside that resistance zone's lower half: a real retrace, not a full recovery. The call is wrong if BTC closes below $52,000, which would mean the capitulation low failed and the sell-off is extending instead of retracing.

## How it works

`main.py` (stdlib only, deterministic) writes the forecast to `/output/entry.txt`. Before writing it validates the entry against the competition gate (UTF-8, 1–280 characters, not only whitespace), and after writing it re-reads the file to verify it holds exactly that text.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
