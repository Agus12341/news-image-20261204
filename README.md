[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Agus12341/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Agus12341/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

# The World Today - Friday 4 December 2026

One image that sums up the world news of Friday 4 December 2026, drawn as a newspaper front page for the make.fun bounty [news-image-20261204](https://make.fun/bounty/news-image-20261204).

The front page leads with Kyiv's day of mourning for the 13 people killed in two days of Russian strikes, then 39 more dated stories across 31 regions - US envoys heading to Moscow after the Abu Dhabi talks, Iran's latest tanker-mine claim in Hormuz, Kim Jong Un's return from China, India's surprise rate hike, and the US jobs report due at 13:30 UTC - each with its source and status, plus a UTC timeline and a ticker with six more of the day's stories. 46 dated stories in all.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` draws `entry.png` itself from the story data in `stories.py` and the 5x7 bitmap font in `font.py`, using only the Python standard library, and writes it to the output directory as `entry.png`. With no `MAKEFUN_OUTPUT_DIR` set it writes to `/output`, as in the grader. The render is deterministic: two runs produce byte-identical output.
