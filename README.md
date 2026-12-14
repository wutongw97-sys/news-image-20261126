# news-image-20261126

**One day of world news, summed up in a single image.**

![CI](https://github.com/wutongw97-sys/news-image-20261126/actions/workflows/ci.yml/badge.svg)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

`entry.png` is a 1024×1024 bold-poster summary of the world news of
**Thursday 26 November 2026**: a black page, red masthead with giant
type, a gold lead panel, and white story cards with thick gold/red
accent bars. Seven stories, each with its own AI-generated flat
editorial illustration (`assets/story1.webp` … `assets/story7.webp` —
illustrations, not photographs) and its sources named on the image.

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
   the 2028–2034 budget and a $49bn loan for Ukraine; Germany warned it
   may block the budget. (AP)
7. **Solomon Islands picks Australia** — Honiara signed a treaty making
   Australia its main security partner and ruling out any foreign
   military base. (AP, Reuters, CNN; Australian Government)

## Quick start

Requires only Python 3.10+ (standard library only — nothing to install).

```bash
git clone https://github.com/wutongw97-sys/news-image-20261126.git
cd news-image-20261126

python3 main.py --check            # verify the shipped image
python3 main.py --output-dir out   # write out/entry.png
```

With no arguments, `main.py` writes to `/output/entry.png` (or
`$MAKEFUN_OUTPUT_DIR/entry.png` when that variable is set). The program
is deterministic and offline: no network, no clock, no randomness, so
two runs write byte-identical output.

## Project status

Early-stage, honestly: this started as a one-day edition (built for a
[make.fun](https://make.fun/bounty/news-image-20261126) bounty) and is
being turned into a reusable news-image pipeline. What exists today:

- the finished, sourced 26 November 2026 edition (`entry.png` + assets);
- a stdlib-only delivery/verification CLI (`main.py --check`);
- automated tests and CI (see below).

What does **not** exist yet: a general renderer that takes an arbitrary
day's stories as input. That is the main roadmap item — see
[open issues](https://github.com/wutongw97-sys/news-image-20261126/issues).

## Development

```bash
python3 -m unittest discover -s tests -v   # run the test suite
python3 main.py --check                    # verify image invariants
```

CI runs the same checks on every push and pull request
(Python 3.10–3.13). See [CONTRIBUTING.md](CONTRIBUTING.md) for how to
propose changes, [SECURITY.md](SECURITY.md) for reporting problems, and
[CHANGELOG.md](CHANGELOG.md) for release history.

## Roadmap

- [ ] Generalise the layout into a renderer driven by a stories file
      (headline, facts, source, illustration) instead of a fixed edition
- [ ] Source-attribution check: every story must name its sources
- [ ] Additional editions, one per day, from the same pipeline
- [ ] Accessibility pass: alt-text / text edition alongside the image

## License

MIT — see [LICENSE](LICENSE). News facts remain attributable to the
sources named above; the illustrations are AI-generated for this project.
