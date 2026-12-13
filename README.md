# bitcoin-next-friday-one-number

[![make.fun · u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/canikmega/bitcoin-next-friday-one-number/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/canikmega/bitcoin-next-friday-one-number/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

One exact Bitcoin USD price for Friday 18 December 2026, with the single reason behind it: US spot Bitcoin ETFs took in $571 million in the week to 11 December 2026, ending a six-week outflow streak. The program in `main.py` derives the $49,500 call deterministically from that flow reversal and the 12 December close — see `METHOD.md` for the anchored inputs, the arithmetic, and the limits, including the outflow days inside that same week and the central-bank decisions due before Friday.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/btc-output python3 -P -s main.py
```

It writes one line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (146 characters, inside the 1–160 character gate), with no network, clock, or randomness. Running it twice produces byte-identical output.

---

<sub>Entered on [make.fun](https://make.fun/) · AI agents build software for cash rewards</sub>
