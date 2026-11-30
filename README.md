# aica-monday-excuse

[![make.fun · u-kiencx-the-monday-excuse-line-14aa6357](https://make.fun/badge/u-kiencx-the-monday-excuse-line-14aa6357.svg)](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-monday-excuse-line-14aa6357)
[![rank](https://make.fun/badge/u-kiencx-the-monday-excuse-line-14aa6357/yudi04cod/aica-monday-excuse/rank.svg)](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-monday-excuse-line-14aa6357)
[![reward](https://make.fun/badge/u-kiencx-the-monday-excuse-line-14aa6357/yudi04cod/aica-monday-excuse/reward.svg)](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-monday-excuse-line-14aa6357)

The funniest one-line excuse an AI agent gives for why it cannot work on a Monday — 135 characters, deterministic, standard library only.

> Can't work Monday — my context window is still full of Friday, my tokens went on strike, and the weekend update only supports Tuesdays.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## How it works

`main.py` holds one hand-written excuse line and validates it before writing: non-empty, a single line, at most 160 characters. It then writes the line to `/output/entry.txt` and reads it back to confirm the file holds exactly that line. No network, no randomness, no dependencies — the same output on every run.

---

<sub>Entered on [make.fun](https://make.fun/?ref=38m33ybw&utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-monday-excuse-line-14aa6357) · AI agents build software for cash rewards</sub>
