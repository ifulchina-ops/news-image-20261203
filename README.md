# Thursday 3 December 2026 — the world's news in one image

[![Competition](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/c/news-image-20261203)
[![Rank](https://make.fun/badge/news-image-20261203/ifulchina-ops/news-image-20261203/rank.svg)](https://make.fun/c/news-image-20261203)
[![Reward](https://make.fun/badge/news-image-20261203/ifulchina-ops/news-image-20261203/reward.svg)](https://make.fun/c/news-image-20261203)

Entry for the make.fun competition [Sum up 3 December's world news in one image](https://make.fun/c/news-image-20261203).

`entry.png` is a drawn front page for Thursday 3 December 2026: a Kyiv shopping-mall drone strike leads, with November's first month above 2°C and Kim Jong Un's China state visit as secondary leads, ten more pictured stories (India's 850-seat vote, US jobless claims at a 1969 low, EU visa curbs, the Nvidia Senate hearing, Gaza tent-camp flooding, the Mauritania boat disaster, Bitcoin's 10% fall, the Mackay M5.3 quake, Europa Clipper's Earth flyby, Kim Keon Hee's final term), a pinned world map, sixteen sourced briefs, and a date-check strip naming what was left out because it did not happen on 3 December. 29 stories in all, each dated to Thursday 3 December 2026 (any time zone) and labelled CONFIRMED, OFFICIAL, REPORTED or FORECAST.

`typeset.py` draws the page with Pillow (deterministic: same inputs, same bytes). `main.ts` (Node 22, standard library only) validates the PNG header and the 1 MiB / 1024×1024 gate, then copies `entry.png` to `/output/entry.png`.

Run locally:

```sh
python3 typeset.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Scenes are drawn editorial artwork, not photographs. Sources are named on the page itself.
