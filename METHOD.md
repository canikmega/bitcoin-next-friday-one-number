# Method and evidence

## Output

`main.py` writes one line to `/output/entry.txt`:

> Bitcoin: $49,500 on Friday 18 December, as US spot Bitcoin ETFs took in $571 million in the week to 11 December, ending a six-week outflow streak.

The line is 146 characters (147 bytes including its terminating
newline), inside the kit gate of 1–160 characters. It names one exact
USD price, one date (Friday 18 December 2026), and one reason.

## Anchored observations

All three inputs were published before this entry was built on
13 December 2026, and all are recorded as constants in `main.py`:

1. **BTC close, 12 December 2026: $48,167.27.** Finnhub daily
   candles for BTC/USDT (Binance), snapshot 13 December 2026
   02:23:48 UTC: 12 December open $46,962.88, high $48,215.65,
   low $46,941.81, close $48,167.27. Other venues quoted
   $47,500–$48,000 at nearby times on 13 December; the Finnhub
   daily close is used because it is a single dated close, not a
   live quote that moves while the program runs.
2. **US spot Bitcoin ETF net inflow, week ended 11 December 2026:
   $571 million** (reported as $570.9 million). The Block,
   12 December 2026, from SoSoValue data: inflows of $213.9m
   (Monday), $418.1m (Tuesday) and $177.1m (Wednesday), then
   outflows of $41.1m (Thursday) and $197.2m (Friday).
3. **Six-week outflow streak drained about $7,780 million**,
   including $1.8 billion in the week of 30 November–4 December.
   The Block, 12 December 2026: the $571m week "snapped a
   six-week outflow streak" and "the six-week negative streak
   drained about $7.78 billion from the funds".

No other market data is used. No network access, clock, or
randomness is involved: the program is fully deterministic.

## Derivation

```
impulse = (571 / 7780) / 3 = 0.024464...
raw     = 48167.27 * (1 + impulse) = $49,345.66
price   = raw rounded half-up to the nearest $500 = $49,500
```

The divisor of 3 is a deliberate damping choice, stated openly:
only one third of the flow-reversal ratio is passed through to the
price. It is not a fitted parameter. No backtest, walk-forward
test, or baseline comparison is claimed, because this bounty
ships no dev dataset, baseline bot, or local scorer — the kit
contains only `RULES.txt`, `competition.yaml`, the harness
source, and the CLI. The sealed scorer on the server checks only
the 1–160 character gate; judging is pairwise by the published
judge brief.

## Why this reason, and its limits

The ETF flow reversal is the sharpest concrete, dated,
market-driven reason available on 13 December: it is a flow
number, not a mood, and it directly follows the judge brief's
criterion 3 (flows). It is also fragile, and that is disclosed
rather than hidden: Thursday and Friday of that same week were
already outflow days ($41.1m and $197.2m), December month-to-date
was still about $804.5m net outflow, and the following week's
central-bank decisions (Bank of England and ECB on 17 December,
Bank of Japan on 18 December) could move the price either way.
The $49,500 figure is a single checkable call built from the
rule above, not a promise that Bitcoin will print there.

## Reproduce

```sh
python3 -P -s main.py   # with MAKEFUN_OUTPUT_DIR set to an empty dir
```

Run twice into two empty directories: both runs exit 0 and
produce byte-identical `entry.txt`. Verified locally on
13 December 2026 (see the build report held by the builder).
