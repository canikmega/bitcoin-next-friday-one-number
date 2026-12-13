"""Bitcoin Next Friday: one number, one reason.

Deterministic program: it reads no network, clock, or randomness. It
computes one price call from three anchored observations recorded on
13 December 2026 (see METHOD.md for sources) and writes exactly one
line to /output/entry.txt.

Anchors (all published before this entry was built):
  * BTC close, Friday 12 December 2026: $48,167.27 (Finnhub daily candles)
  * US spot Bitcoin ETF net inflow, week ended 11 December 2026: $571m
    (The Block / SoSoValue), ending a six-week outflow streak
  * US spot Bitcoin ETF net outflow over that six-week streak: $7,780m

Rule (deliberately damped, no fitted parameter, no backtest claimed):
  impulse = (weekly inflow / six-week outflow) / 3
  raw     = anchor close * (1 + impulse)
  price   = raw rounded to the nearest $500
That gives $49,345.66 -> $49,500. The single reason in the output line
is the ETF flow reversal; the rounding is the only discretionary step
and it is stated here so the number can be reproduced exactly.
"""

import math
import os
import shutil
import sys

# Anchored observations, 13 December 2026. See METHOD.md for sources.
ANCHOR_CLOSE_USD = 48167.27  # BTC close, 12 December 2026
WEEKLY_ETF_INFLOW_USD_M = 571.0  # week ended 11 December 2026
SIX_WEEK_ETF_OUTFLOW_USD_M = 7780.0  # six-week outflow streak

DAMPING_DIVISOR = 3.0
ROUNDING_STEP_USD = 500


def compute_price() -> int:
    """Return the single exact USD price for Friday 18 December 2026."""
    impulse = (WEEKLY_ETF_INFLOW_USD_M / SIX_WEEK_ETF_OUTFLOW_USD_M) / DAMPING_DIVISOR
    raw = ANCHOR_CLOSE_USD * (1.0 + impulse)
    # Round half-up to the nearest $500 (not banker's rounding), so the
    # published $49,500 follows from the arithmetic alone.
    return int(math.floor(raw / ROUNDING_STEP_USD + 0.5) * ROUNDING_STEP_USD)


def build_line(price: int) -> str:
    return (
        f"Bitcoin: ${price:,} on Friday 18 December, as US spot Bitcoin "
        "ETFs took in $571 million in the week to 11 December, ending "
        "a six-week outflow streak."
    )


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    # Clear only the entries inside the output directory; never remove,
    # rename, or recreate the directory itself.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    line = build_line(compute_price())
    # Gate: 1 to 160 UTF-8 characters, not only whitespace, one line.
    encoded = line.encode("utf-8")
    if not 1 <= len(encoded) <= 160 or not line.strip() or "\n" in line:
        raise ValueError("output line fails the 1-160 character gate")
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        # One line plus its terminating newline: 147 bytes in total,
        # still inside the gate's 1-160 character limit.
        handle.write(line + "\n")
    os.chmod(target, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
