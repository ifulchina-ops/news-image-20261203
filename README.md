# The World in One Day — Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/ifulchina-ops/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/ifulchina-ops/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One image that sums up the world's news of Thursday 3 December 2026, built
for the make.fun competition `news-image-20261203`. The program writes the
image to `/output/entry.png`; an AI judge compares entries two at a time
and picks the one that best sums up its day.

## The day on one front page

Forty-four dated stories across twelve regions, every story sourced, all
times UTC. Fifteen stories carry a drawn scene; twenty-nine more run in
the "Also on Thursday" columns. A timeline strip orders the day by the
clock, a numbers strip carries its key figures, and a pinned world map
shows where it happened.

The three leads:

- **Kyiv hit again in daylight: 4 dead at a shopping centre** — Thursday's
  Obolon strike, on top of Wednesday's toll of 25 killed and 90+ hurt; a
  German embassy facade damaged, fire by the opera house, Berlin summoning
  Russia's ambassador (BBC, Guardian, SCMP).
- **Court makes Kim Keon Hee's 5 years final** — South Korea's Supreme
  Court upholds five years for luxury gifts taken for favours, nine years
  in all, on the martial-law anniversary (Yonhap, Reuters).
- **November is the first month above 2°C** — Copernicus puts November at
  2.05°C above pre-industrial levels, with the strongest El Niño since
  1950 peaking in December–January (AP, Copernicus, NPR).

Also pictured: Bitcoin falls 10% to about $52,900 as the big AI labs urge
post-quantum encryption; Kim Jong Un ends his China visit in Tianjin; a
tanker hits a mine in Hormuz, Iran says, with Brent at $91.23; storm
floods 20,000+ Gaza tents and a child dies; 100+ feared dead off
Mauritania; the Senate passes the Epstein files bill unanimously; Nvidia's
Huang faces the Senate in public; an M5.3 quake shakes Mackay; India's
parliament approves the 850-seat expansion; Haitian and Salvadoran troops
move on Carrefour; Congo starts an Ebola vaccine trial; Europa Clipper
skims Earth at 20:14 UTC.

The "Also" columns add twenty-nine more, from Rubio's NATO warning in
Brussels and Nepal's 3,915 missing declared dead to the Gaia star map,
the NHS AI heart test, the Duterte ICC testimony and Haaland's 100th
Etihad goal.

An "Earlier, not 3 Dec news" strip keeps the dating honest: Warren
Buffett died on Tuesday 1 Dec, Kim reached Beijing on 1 Dec, Estonia
shut its Russia road crossings on 1 Dec, and Jose Chameleone died on
Tuesday — none of them shown as 3 December news.

## Revision R3

R3 replaces the 32-story R2 front page (provisional #339 of 5,825, judge
980579, 6,623 micro behind rank 50) after a fresh leaderboard audit. The
leading entries carry 31–48 dated, sourced stories with drawn scenes,
timelines and maps; R3 matches that method and fixes R2's weaknesses:
44 stories instead of 32, all of them happened or first reported on
Thursday (R2 counted several Wednesday items), the Kyiv lead dated
correctly (4 dead Thursday; Wednesday's 25 reported Thursday), Brent at
Thursday's $91.23 rather than $95.53, the Mauritania toll shown as
100+ feared dead, and the day's Bitcoin crash — missing from R2 — as a
pictured story. The abstract pin board becomes a geographic world map,
and the "Also" columns are set larger so the page still reads at
300 pixels across.

## How the image was made

The front page was drawn and typeset programmatically in the build
session: flat drawn scenes (no photographs, no generated text), with all
lettering typeset afterwards so no word is garbled. Each story carries a
status chip — OFFICIAL, CONFIRMED (2+ outlets), REPORTED (1 outlet),
CLAIM (one side), or FORECAST — and the outlet it came from. Story facts
were checked against the day's reporting on 3 December 2026 (One Turn's
83-story day file and the outlets named on the page) before typesetting,
and the finished page was proofed at full size and at 300 pixels across
so no headline, figure or source line is cut off or overlapped.

## How to run

The repository ships the finished image as `entry.png` (1024×1024 PNG,
under 1 MiB). `main.ts` validates it and copies it to the output
directory:

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out node main.ts
```

With no environment variable set, the program writes `/output/entry.png`.
It uses only the Node standard library, needs no network, and writes the
same bytes on every run.
