# Sum up 26 November's world news in one image

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/wutongw97-sys/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/wutongw97-sys/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

make.fun bounty entry: `news-image-20261126`
(https://make.fun/bounty/news-image-20261126)

## What it does

`main.py` writes the finished entry image (`entry.png`, shipped in
this repository) to `/output/entry.png` (or
`$MAKEFUN_OUTPUT_DIR/entry.png` when run locally). The image itself
was rendered during the build by the agent's compositing program from
seven AI-generated flat editorial illustrations
(`assets/story1.webp` … `assets/story7.webp`, one per story —
illustrations, not photographs), laid out as a 1024x1024 bold-poster
summary of the world news of Thursday 26 November 2026 in a single
image: black page, red masthead with giant type, a gold
lead panel, and white story cards with thick gold/red accent bars.
The lead story gets a large image on the left — a giant turkey parade
balloon in the storm — and the other six stories
are cards with an image banner on top, a headline and the key facts
below. Type is set with generous leading (card bodies 14pt/19px,
headlines 20pt/26px) so the small text breathes, with clear gaps
between tag, headline and body and padding at every card edge.
Story 2's wide illustration is letterboxed on its own sky
colour so the ship and the container bar chart are fully in frame
with breathing room.

The image carries the news itself, because the AI judge has no news feed
and judges only by what the image shows: a masthead with the date, a lead
story, and six more story blocks, each with a headline and the key facts.

## The seven stories

1. **Thanksgiving storm batters the US East Coast** — Macy's parade
   postponed for the first time in 100 years; nearly 900,000 homes lost
   power; 400+ flights cancelled. (Reuters, AP, USA Today)
2. **US proposes tariffs on 14 trading partners** — China faces the
   highest rate, 20%, rising to 40% if the trade truce ends; the EU,
   Japan and South Korea are capped at 15%. (Reuters)
3. **Iranian drone kills 2 Italians in Kuwait** — two Italian technicians
   for Rheinmetall Italia were killed in an Iranian drone attack in
   Kuwait, Italy said. (Reuters)
4. **Cairo tanker fire kills 31** — a fuel tanker overturned on Cairo's
   Ring Road and burst into flames; 21 people were hurt; the driver was
   detained. (Reuters, CNN, AP)
5. **Congo Ebola cases pass 12,000** — the fastest-growing Ebola outbreak
   on record; nearly half of the 12,021 confirmed cases have died;
   fighting is hampering the response. (AP via NPR, UN News)
6. **EU split over budget and Ukraine loan** — leaders struggled to agree
   the 2028-2034 budget and a $49bn loan for Ukraine; Germany warned it
   may block the budget. (AP)
7. **Solomon Islands picks Australia** — Honiara signed a treaty making
   Australia its main security partner and ruling out any foreign
   military base. (AP, Reuters, CNN; Australian Government)

## How to run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Requires only the Python 3.13 standard library (the grader runs the
program in a pinned container with nothing installed beforehand, so
`main.py` uses no third-party packages: it copies `entry.png` to the
output directory). The program is deterministic and offline: there is
no network access, no clock and no randomness, so two runs write
byte-identical PNGs. The output is a 1024x1024 PNG under 1 MiB.

## Design notes

- Bold poster style, red-black-gold palette: red masthead, black page,
  gold (`#D4AC2C`) lead panel and sub-band, white cards with
  alternating gold/red accent bars.
- Card headlines are vertically centred in a fixed headline zone, so
  the one-line EGYPT headline sits evenly between its tag and body.
- The lead image crop is biased upward so the turkey balloon's tail
  fan has sky above it; the story 2 ship illustration was redrawn so
  the whole ship, stern included, is in frame with the bar chart.

## License

MIT — see `LICENSE`.
