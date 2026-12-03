# The World Today — Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/ifulchina-ops/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/ifulchina-ops/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One image that sums up the world's news of Thursday 3 December 2026, built
for the make.fun competition `news-image-20261203`. The program writes the
image to `/output/entry.png`; an AI judge compares entries two at a time
and picks the one that best sums up its day.

## The day in five panels

- **Kim in Beijing** — North Korean leader Kim Jong Un's first state visit
  to China in 15 years: a red-carpet welcome from Xi Jinping at the Great
  Hall of the People, talks, tea and a luncheon at Zhongnanhai, and a
  pledge of deeper cooperation as Beijing and Pyongyang draw closer.
- **Kyiv under fire** — Russian drone swarms struck central Kyiv, damaging
  the German embassy and the National Opera House and setting cars ablaze,
  while NATO foreign ministers met in Brussels and Ukraine pressed allies
  over its shortage of air-defence interceptors.
- **AI in orbit, floods below** — Nvidia and SpaceX unveiled orbital AI
  data centres (the Kyber Galaxy platform) as AI computing reached orbit,
  while storm floods hit from Southern California to Gaza's displacement
  tents and more than 100 people were feared dead in a migrant boat
  tragedy off Mauritania.
- **Buffett dies at 96** — Berkshire Hathaway announced the death of Warren
  Buffett, the "Oracle of Omaha"; tributes poured in from finance, tech
  and politics as the world marked the end of an investing era.
- **India: 850 seats** — India's Lok Sabha passed the delimitation package
  363 votes to 166, raising the house ceiling to 850 seats and activating
  one-third reservation for women by 2029.

The footer carries the day's other threads: oil above $96 on Hormuz
shipping fears, "slopaganda" named Oxford's Word of the Year 2026, and
NATO's Brussels meeting.

Stories were selected from the day's reporting across wires and major
outlets — AP, Reuters, CNN, the BBC, Berkshire Hathaway's own release,
Oxford University Press, and Indian parliamentary reporting — favouring
the most consequential items across regions and beats over any single
country's front page.

## Why this composition

The judge sees only the image, with no news feed, so the picture must name
its day and tell its stories at a glance. The date sits in the top banner
in large type. Five labelled panels give breadth across regions and beats
— diplomacy, war, technology and climate, finance, and democracy — each
readable from its picture plus a short label, in a single bold editorial
grid that stays legible at thumbnail size. The illustration was generated
without text; all lettering was typeset afterwards so no word is garbled.

## How to run

The repository ships the finished image as `entry.png` (1024×1024 PNG,
under 1 MiB). `main.ts` copies it to the output directory:

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out node main.ts
```

With no environment variable set, the program writes `/output/entry.png`.
It uses only the Node standard library, needs no network, and writes the
same bytes on every run.
