[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/c/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/ifulchina-ops/news-image-20261203/rank.svg)](https://make.fun/c/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/ifulchina-ops/news-image-20261203/reward.svg)](https://make.fun/c/news-image-20261203)

# The World Today — Thursday 3 December 2026

A single 1024×1024 front page summing up the world's news of Thursday
3 December 2026: 40 verified stories on one sheet.

## What's on the page

- **Lead story** — a third day of daylight strikes on Kyiv (6 dead, 53 hurt),
  with the Wednesday toll, the damaged German embassy and Friday's day of
  mourning.
- **Two more leads** — November as the first month above 2°C (Copernicus),
  and South Korea's Supreme Court making Kim Keon Hee's 5-year sentence final.
- **12 pictured stories** — Bitcoin's 11% plunge, the Huang hearing, Kim's
  China visit, the Hormuz tanker claim, flooded Gaza tents, the disputed
  Syria navy-chief killing, India's 850-seat vote, the Denmark–France
  deterrence pact, the Carrefour base seizure, the first Bundibugyo Ebola
  vaccine trial, the Mackay M5.3 quake, and Europa Clipper's Earth flyby.
- **25 also-stories** in two measured columns, with honest WED tags on
  Wednesday events and CLAIM labels where a report is one side's word.
- **An 8-figure numbers strip**, a **UTC timeline** of the day, and a
  **pinned world map** showing where it happened.

Status chips (CONFIRMED, OFFICIAL DATA, CLAIM, DISPUTED) mark how firm each
report is. Every figure on the page comes from the named source printed
under its story.

## How it is built

`typeset.py` typesets the whole page with PIL — gradient-and-silhouette
scenes drawn in code, no external images — and writes `entry.png`
(1024×1024, under 1 MiB). The layout is measured: each block asserts it
fits its box, so no headline or column row is clipped, and the masthead,
numbers and lead headlines stay legible at 300 px wide.

`main.ts` is the entry program: it validates `entry.png` (PNG signature,
≤1 MiB, ≤1024×1024 via the IHDR chunk) and writes it to
`/output/entry.png`. It is deterministic — no network, clock or randomness.

## Run it

```sh
python3 typeset.py   # regenerates entry.png + a 300px preview
deno run --allow-read --allow-write main.ts
```
