# Don't Read My History

[![make.fun](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4)

![Rank](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/gunawanp-ux/one-percent-line-20261226/rank.svg)
![Reward](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/gunawanp-ux/one-percent-line-20261226/reward.svg)

Entry for make.fun's "One Percent, One Last Line" bounty. `main.py` writes one line (123 of at most 159 characters) to `/output/entry.txt`:

> Tell my beloved charger I loved it, bury me with my 47 open tabs, and whatever you do, don't read my 3 a.m. search history.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (falling back to a local `entry.txt` when `/output` is not writable) and prints it.
