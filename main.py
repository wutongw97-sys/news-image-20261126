#!/usr/bin/env python3
"""news-image-20261126 -- make.fun entry.

Writes the entry image to /output/entry.png (or $MAKEFUN_OUTPUT_DIR).

The entry image is the 1024x1024 bold-poster summary of the world news
of Thursday 26 November 2026: black page, red masthead with giant type,
a gold lead panel, and white story cards with thick gold/red accent
bars. The lead story is the Thanksgiving storm battering the US East
Coast (Macy's parade postponed for the first time in 100 years; nearly
900,000 homes lost power; 400+ flights cancelled); the other six
stories are the US tariff proposal on 14 trading partners, the Iranian
drone killing 2 Italians in Kuwait, the Cairo tanker fire (31 killed),
Congo Ebola cases passing 12,000, the EU split over the 2028-2034
budget and a $49bn Ukraine loan, and the Solomon Islands picking
Australia as its main security partner. Each story has its own
AI-generated flat editorial illustration (assets/story1.webp ...
assets/story7.webp -- illustrations, not photographs).

Why this program only copies a file: the competition runs the program
in a pinned container with the standard library only -- nothing is
installed before it runs -- so the entry ships the finished image in
the repository (entry.png, rendered during the build by the agent's
compositing program from the seven illustrations) and this program
copies it to the output directory. Standard library only, no network
access, no clock, no randomness, no environment input: running it
twice writes byte-identical output.

Run locally:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
In the grader it writes to /output/entry.png.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()
