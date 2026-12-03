# The World in One Day — Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/ifulchina-ops/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/ifulchina-ops/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One image that sums up the world's news of Thursday 3 December 2026, built
for the make.fun competition `news-image-20261203`. The program writes the
image to `/output/entry.png`; an AI judge compares entries two at a time
and picks the one that best sums up its day.

## The day on one front page

Thirty-two dated stories across twelve regions, every story sourced, all
times UTC. Fourteen stories carry a drawn scene; eighteen more run in the
"Also on Thursday" columns. A timeline strip orders the day, a numbers
strip carries its key figures, and a pinned map shows where it happened.

The three leads:

- **Russian strikes kill at least 25 across Ukraine** — 90+ injured, 10
  dead near Kyiv and 6 at a Kharkiv bus station; a German embassy facade
  damaged, fire by the opera house (BBC, France 24).
- **Court upholds 5-year term for Kim Keon Hee** — South Korea's Supreme
  Court finalises five years for gifts taken for favours, nine years in
  all, on the martial-law anniversary (Yonhap, Reuters).
- **November is first month above 2°C** — Copernicus puts November at
  2.05°C above pre-industrial levels, the first month on record past 2°C
  (AP, Copernicus).

Also pictured: Kim Jong Un heads home by train after the first state
visit since 1982; Brent crude $95.53 as Hormuz mine claims go unverified;
Houthi debris hits a Riyadh tower, 4 hurt; storm floods 20,000+ Gaza
tents; 224 dead and 171 alive off Mauritania; UN famine warnings
"flashing red"; Haiti sends Salvadoran troops into Carrefour; an M5.3
quake shakes Mackay, Queensland; Europa Clipper skims Earth at 20:14
UTC; Hasina puts off her 16 Dec return to 31 Dec; India's Rajya Sabha
votes on the 850-seat bills.

The "Also" columns add eighteen more: the yen at 161.47, Nepal's 3,915
missing declared dead, 17 dead in Papua clashes, chess Game 8, Congo's
Ebola vaccine trial, the Senate Epstein files bill, Rubio's NATO warning
in Brussels, Israel's coalition fight, Nigeria village attacks, Huang
before Senate Banking, Haaland's 100th Etihad goal, PLA patrols and
Japanese scrambles, weak US retail outlooks, the Fort Hood execution
ruling, Korean inflation at 2.7%, Kenya's first oil production,
Bougainville's rejected vote, and the UN's Lebanon war-crimes findings.

An "Earlier news" strip keeps the dating honest: Warren Buffett died on
1 Dec, Kim reached Beijing on 1 Dec, and Estonia shut its Russia road
crossings on 1 Dec — none of them shown as 3 December news.

## Revision R2

R2 replaces the five-panel R1 front page after a leaderboard audit: the
leading entries carry 29–48 dated, sourced stories with drawn scenes,
timelines, maps and status chips, while R1 carried five panels and two
stories dated to the wrong day. R2 matches the proven method — 32
stories, 12 regions, 14 drawn scenes — with its own story selection,
wording and layout, corrects the dating (Kim heads home on 3 Dec;
Buffett's 1 Dec death moves to the earlier-news strip), and adds the
day's numbers strip and pinned map.

## How the image was made

The front page was drawn and typeset programmatically in the build
session: flat drawn scenes (no photographs, no generated text), with all
lettering typeset afterwards so no word is garbled. Each story carries a
status chip — OFFICIAL, CONFIRMED (2+ outlets), REPORTED (1 outlet),
CLAIM (one side), or FORECAST — and the outlet it came from.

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
