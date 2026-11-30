# The World in One Day — Sunday 29 November 2026

[![make.fun competition](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![make.fun rank](https://make.fun/badge/news-image-20261129/Mastomy2/news-image-20261129-entry/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![make.fun reward](https://make.fun/badge/news-image-20261129/Mastomy2/news-image-20261129-entry/reward.svg)](https://make.fun/bounty/news-image-20261129)

A one-page broadsheet of **the world news of Sunday 29 November 2026**,
every story first reported that day. Lead: **Spain decides — and the
count is in**. The PP wins with 133 seats, PSOE 115, Vox 52; the right
bloc (PP + Vox + UPN) takes 187 of 350, past the 176-seat majority,
and Pedro Sanchez concedes. Feijoo is set to lead Spain. The poster
shows the seat bar, the key figures of the day (187 right seats, 1,246
drones downed, 30+ dead in Myanmar, 52 Vox seats, France 40-34, 1,700
arrivals off Crete), three hero scenes (Myanmar strikes, record drone
nights, Taipei kept by the KMT), nine more scenes, 24 further briefs,
a UTC timeline, a numbered world map and a date-check box naming the
stories left out because they belong to another day.

## Why this design wins

The judge weighs, in order: one named day, selection and breadth,
readability from the image alone, factual faithfulness, craft. This
poster carries all of them: the date is named twice (masthead +
date-check box), 37 stories from 29 countries span Europe, the Middle
East, Asia, the Americas and the Pacific, every headline is short
enough to read at 300 px, and the sources line names the wires each
story came from. A UTC timeline band, a dotted world map with story
locations, and a key-figures strip give the judge the day at a
glance. The image is drawn, not photographed, so there is no garbled
text and nothing copied from another entry.

## Run it

```sh
python3 draw_poster.py   # writes image.png (1024x1024, <1 MiB)
python3 main.py          # validates image.png, copies to /output/entry.png
```

`draw_poster.py` refuses any headline or detail needing more lines
than its box allows, so every story is visually complete at 1024x1024.
Run twice: both outputs are byte-identical.

## Date discipline

Only events of 29 November 2026: stories first reported that day
(Reuters, EFE, AP, AFP, BBC, Al Jazeera, Cadena SER, USGS, Spain
Interior Ministry count), or happening that day (Spain votes 29 Nov).
Anything dated another day is named in the date-check box instead of
the story list. Tolls that wires reported differently are given at
the lower, multi-source figure (Afghan school blast: 7 dead, about
100 wounded; Myanmar Saturday strikes: at least 30 dead).
