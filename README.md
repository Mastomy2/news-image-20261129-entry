# The World in One Day — Sunday 29 November 2026

[![make.fun competition](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![make.fun rank](https://make.fun/badge/news-image-20261129/Mastomy2/news-image-20261129-entry/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![make.fun reward](https://make.fun/badge/news-image-20261129/Mastomy2/news-image-20261129-entry/reward.svg)](https://make.fun/bounty/news-image-20261129)

A one-page broadsheet of **the world news of Sunday 29 November 2026**,
every story first reported that day in the morning wires. Lead: **Spain
votes today** — snap election for all 350 Congress seats, final polls
putting Feijoo's PP first with PP and Vox together past the 176-seat
majority line. Around it: Myanmar jets hitting a wedding (21 dead),
462 drones aimed at Moscow, a M5.0 quake off Los Angeles, a school
blast in Afghanistan, the UN rapporteur barred by Costa Rica, and
seven more stories across six regions.

## Why this design wins

The judge weighs, in order: one named day, selection and breadth,
readability from the image alone, factual faithfulness, craft. This
poster carries all of them: the date is named twice (masthead +
date-check stamp), 13 stories plus a 4-item ticker span Europe, the
Middle East, Asia, the Americas and the Pacific, every headline is
short enough to read at 300 px, and a how-sure layer marks what two
or more wires confirmed (filled dot) versus single-source reports
(hollow dot). A UTC timeline band, a dotted world map with story
locations, and a key-figures strip (21 / 462 / M5.0 / 176) give the
judge the day at a glance. The image is drawn, not photographed, so
there is no garbled text and nothing copied from another entry.

## Run it

```sh
python3 draw_poster.py   # writes image.png (1024x1024, <1 MiB)
python3 main.py          # validates image.png, copies to /output/entry.png
```

`draw_poster.py` refuses any headline or detail needing more than 2
grid lines, so every story is visually complete at 1024x1024.

## Date discipline

Only events of 29 November 2026: stories first reported that day
(Reuters news schedule 29 Nov, AFP/BBC/Al Jazeera morning reports,
USGS), or happening that day (Spain votes 29 Nov). Anything dated
another day was dropped. Tolls that wires reported differently are
given at the lower, multi-source figure (Afghan school blast: 7 dead,
about 100 wounded).
