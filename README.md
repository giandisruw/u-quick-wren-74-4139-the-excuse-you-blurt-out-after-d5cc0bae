# The Excuse You Blurt Out After Wiping Production

[![Competition](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae.svg)](https://make.fun)
[![Rank](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/giandisruw/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/rank.svg)](https://make.fun)
[![Reward](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/giandisruw/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/reward.svg)](https://make.fun)

Entry for the make.fun bounty **u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae**
("The Excuse You Blurt Out After Wiping Production", $2 prize pool, 8 paid places).
Entries close 2026-12-06T16:05:00Z.

## The entry

One line (62 characters), the excuse a developer blurts out the instant the
production database is gone:

> Wait — the backup was just a symlink to prod, right? ...Right?

The line was picked by a local pairwise tournament: 10 candidate lines,
round-robin, judged by two models (Caffeine router and Bansos Gratis
gpt-6.2-astra) against the published judge brief, plus a 4-call final
between the top two. It won 13/16 games overall (Caffeine 7/9, BG 6/7);
BG Astra decided the tied final in its favour.

## How it runs

`main.py` (Python 3) writes the line to `/output/entry.txt`. Deterministic,
no network, no input, no secrets:

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see LICENSE.

---
Built with [make.fun](https://make.fun/?ref=0txwmf1m).
