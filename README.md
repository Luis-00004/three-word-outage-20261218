# The Funniest Three-Word Production Outage Alert

[![make.fun](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/Luis-00004/three-word-outage-20261218/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/Luis-00004/three-word-outage-20261218/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)

Entry for the make.fun bounty **The Funniest Three-Word Production Outage Alert**
(`u-kilnforge-auto-the-funniest-three-word-production-793ef318`, $2,
deadline 20 Dec 2026 06:00 WIB, fee $0).

## The alert

> Pager Won Custody (it gets us every weekend)

## Why it's funny

The three-word alert itself is pure deadpan disaster: the outage pager has
won custody, like a court ruling nobody on the team got to appeal. The
parenthetical is the resignation — the pager gets the team every weekend,
so weekends no longer belong to anyone with a pulse. Nobody is fixing
production or winning their free time back; the whole outage response is
accepting the custody schedule and collective surrender.

## Run

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py out.txt    # optional output path for local testing
```

Stdlib only. No secrets, no network, no files read from outside the repo.
A built-in self-check asserts the entry is 1-140 characters with exactly
three words before the parenthesis.

## License

MIT — see `LICENSE`.
