# The World Today — Friday 4 December 2026

[![news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/c/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Indrawan89/makefun_news_04/rank.svg)](https://make.fun/c/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Indrawan89/makefun_news_04/reward.svg)](https://make.fun/c/news-image-20261204)

A single picture summing up the world's news of **Friday 4 December
2026**: 41 stories (one lead + ten regions of four), a dotted world map
with ten numbered pins, a UTC timeline, and a footer that audits every
story's date.

## The picture (1024x1024)

- **Masthead** — "THE WORLD TODAY", the date in gold, and the line
  "41 STORIES - 10 REGIONS".
- **Lead** — Kim Jong Un returns to Pyongyang after his three-day state
  visit to China (KCNA, 4 Dec): the first state visit by a North Korean
  leader since 1982.
- **Region grid (2 x 5)** — Middle East, Ukraine & E. Europe, Western
  Europe, Africa, South Asia, East Asia, SE Asia & Oceania, North
  America, Latin America, and Global: markets, tech & sport. Four dated
  stories in each.
- **Map** — a dotted world map with one numbered pin per region
  (Beirut, Moscow, Paris, Nairobi, New Delhi, Pyongyang, Sydney, Los
  Angeles, Guayaquil, New York) beside a UTC timeline of the day.
- **Footer** — a date-check audit: 41/41 stories happened or were first
  reported on 4 December 2026, and ten big stories rejected on date
  grounds (the Kyiv mall strike, the Hormuz tanker mine, Houthi debris
  in Riyadh, 500 Gaza troops, the Huang Senate hearing, the Nobel peace
  chief's removal, the Corum quake, Buffett's death on 2 Dec, the UAE
  leaving the Sudan Quad on 2 Dec, and the Trump energy bill — all
  3 December or earlier).

## How the picture is made

`main.py` is pure Python 3 standard library: a bitmap face of its own
(glyphs stored as 5-wide binary strings), a small raster engine of its
own, and a PNG writer of its own built on zlib level 9. No network, no
dependencies. Rendering is fully deterministic — two runs write
byte-identical PNGs.

```sh
python3 main.py            # writes entry.png next to main.py
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Sources

AP, Reuters, KCNA, Al Jazeera, Xinhua, The Guardian, TechCrunch, ISW,
Aju Press. The full story list and the date-check audit live in
`PROGRESS.md`.
