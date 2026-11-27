# global-observer-news-20261126

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/klgo-ter/global-observer-news-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/klgo-ter/global-observer-news-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A single `1024×1024` front-page broadsheet for **Thursday 26 November 2026**, rendered deterministically by `main.py`. It sums up **36 dated and sourced stories** across **10 world regions** and **18 fields**, featuring **13 original vector scene drawings**, a **10-milestone UTC timeline**, a **world map with numbered pins**, and an explicit **date-check strip** excluding pre-26-November stories.

## Run

```sh
python3 main.py --build-image              # render ./entry.png locally
MAKEFUN_OUTPUT_DIR=./out python3 main.py   # deterministic grader entrypoint -> ./out/entry.png
```
