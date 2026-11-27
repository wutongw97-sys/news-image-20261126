#!/usr/bin/env python3
"""news-image-20261126 -- make.fun entry, BOLD POSTER restyle.

Composites AI-generated flat editorial illustrations (assets/storyN.webp,
one per story -- illustrations, not photographs) into a 1024x1024
bold-poster summary of the world news of Thursday 26 November 2026.

Bold poster style: black page, a red masthead with giant type, a gold
lead panel, white story cards with thick gold/red accent bars and
sharp corners. Text always sits on a solid block (gold, white or the
red masthead) so contrast stays high. Palette is strictly red-black-
gold: red (214,28,36), black (13,13,18) and true gold #D4AC2C
(212,172,44) -- rich enough to read as gold, not lemon yellow, and
dark enough for black type on it (~8.9:1).

Deterministic and offline: every headline and fact is embedded below,
the illustration files are read from the repository, there is no
network access, no clock, no randomness and no environment input.
Running the program twice writes byte-identical output.

Typography: generous leading so the small text breathes -- card
bodies 14pt/19px, card headlines 20pt/26px, lead body 18pt/25px,
lead headline 32pt/40px, with clear gaps between tag, headline and
body inside each card and padding at every card edge.

Story 2 fix: its wide illustration is letterboxed (contained, not
centre-cropped) on its own sky colour, so the ship and the container
bar chart are fully visible with breathing room on both sides; the
asset was redrawn so the ship's stern is fully in frame.

v12 fixes: (1) card headlines are vertically centred in the fixed
headline zone, so the one-line EGYPT headline no longer leaves a
larger gap above the body than the two-line ones; (2) the lead
image crop is biased up (centering 0.5, 0.25) so the balloon's tail
fan has sky above it instead of being clipped at the top edge.

Run locally:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
In the grader it writes to /output/entry.png.
"""

import os

from PIL import Image, ImageDraw, ImageFont, ImageOps

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))

# --- Palette: red-black-gold -------------------------------------------
BLACK = (13, 13, 18)
RED = (214, 28, 36)
GOLD = (212, 172, 44)  # #D4AC2C, true gold: reads gold (not lemon yellow)
WHITE = (255, 255, 255)
CARD = (255, 255, 255)
INK = (13, 13, 18)
BODY = (38, 38, 46)
GREY = (232, 232, 238)
SKY2 = (201, 230, 248)  # story 2 illustration sky, used as pad colour

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = font("DejaVuSans-Bold.ttf", 62)
F_SUB = font("DejaVuSans-Bold.ttf", 22)
F_LEAD_HEAD = font("DejaVuSans-Bold.ttf", 32)
F_LEAD_BODY = font("DejaVuSans.ttf", 18)
F_HEAD = font("DejaVuSans-Bold.ttf", 20)
F_BODY = font("DejaVuSans.ttf", 14)
F_TAG = font("DejaVuSans-Bold.ttf", 15)
F_FOOT = font("DejaVuSans.ttf", 14)


def wrap(draw, text, fnt, max_width):
    lines = []
    for paragraph in text.split("\n"):
        words = paragraph.split()
        line = ""
        for word in words:
            trial = (line + " " + word).strip()
            if draw.textlength(trial, font=fnt) <= max_width:
                line = trial
            else:
                if line:
                    lines.append(line)
                line = word
        if line:
            lines.append(line)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_width, fill, line_h, max_lines=None):
    lines = wrap(draw, text, fnt, max_width)
    if max_lines is not None:
        lines = lines[:max_lines]
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += line_h
    return y


def load_asset(n, tw, th, centering=(0.5, 0.5)):
    """Load assets/storyN.webp, centre-crop to (tw, th), deterministic."""
    path = os.path.join(HERE, "assets", "story%d.webp" % n)
    im = Image.open(path).convert("RGB")
    return ImageOps.fit(im, (tw, th), method=Image.LANCZOS, centering=centering)


def load_asset_contain(n, tw, th, pad):
    """Load assets/storyN.webp, letterbox it into (tw, th) on `pad`.

    Nothing is cropped: the whole illustration stays visible, with the
    pad colour filling the leftover sides.
    """
    path = os.path.join(HERE, "assets", "story%d.webp" % n)
    im = Image.open(path).convert("RGB")
    return ImageOps.pad(im, (tw, th), method=Image.LANCZOS, color=pad,
                        centering=(0.5, 0.5))


# (asset no., tag, tag colour, headline, body) -- facts unchanged,
# wording shortened only to fit the image-led layout
STORIES = [
    (
        1, "USA", RED,
        "Thanksgiving storm batters the US East Coast",
        "Macy's parade postponed for the first time in 100 years. "
        "Nearly 900,000 homes lost power; 400+ flights cancelled.",
    ),
    (
        2, "TRADE", GOLD,
        "US proposes tariffs on 14 trading partners",
        "China: 20%, rising to 40% if the truce ends. EU, Japan and "
        "South Korea capped at 15%.",
    ),
    (
        3, "MIDDLE EAST", RED,
        "Iranian drone kills 2 Italians in Kuwait",
        "Two Italian technicians for Rheinmetall Italia killed in an "
        "Iranian drone attack in Kuwait.",
    ),
    (
        4, "EGYPT", GOLD,
        "Cairo tanker fire kills 31",
        "A fuel tanker overturned on the Ring Road and burst into "
        "flames; 21 hurt. Driver detained.",
    ),
    (
        5, "HEALTH", RED,
        "Congo Ebola cases pass 12,000",
        "Nearly half of the 12,021 confirmed cases have died -- the "
        "fastest-growing outbreak on record.",
    ),
    (
        6, "EUROPE", GOLD,
        "EU split over budget and Ukraine loan",
        "Leaders struggled to agree the 2028-2034 budget and a $49bn "
        "Ukraine loan. Germany may block it.",
    ),
    (
        7, "PACIFIC", RED,
        "Solomon Islands picks Australia",
        "Honiara signed a treaty making Australia its main security "
        "partner; no foreign military base.",
    ),
]


def tag_block(draw, x, y, tag, colour):
    """Poster-style tag: solid colour square + tag text.

    Gold text on white is too weak (~2.4:1), so gold-accent tags get
    black text; red-accent tags keep red text.
    """
    draw.rectangle([x, y + 2, x + 12, y + 14], fill=colour)
    text_fill = INK if colour == GOLD else colour
    draw.text((x + 20, y), tag, font=F_TAG, fill=text_fill)


def main():
    img = Image.new("RGB", (W, H), BLACK)
    draw = ImageDraw.Draw(img)

    # --- Masthead: red band, giant white type, gold sub-band ----------
    draw.rectangle([0, 0, W, 100], fill=RED)
    title = "26 NOVEMBER 2026"
    tw = draw.textlength(title, font=F_TITLE)
    draw.text(((W - tw) / 2, 22), title, font=F_TITLE, fill=WHITE)
    draw.rectangle([0, 100, W, 132], fill=GOLD)
    sub = "WORLD NEWS IN ONE IMAGE"
    sw = draw.textlength(sub, font=F_SUB)
    draw.text(((W - sw) / 2, 106), sub, font=F_SUB, fill=BLACK)

    # --- Lead story: image left, solid gold panel right ----------------
    lead = STORIES[0]
    lx, ly, lw, lh = 24, 144, W - 48, 268
    # centering (0.5, 0.25): the balloon's tail fan tops out at y~120/1280
    # in the asset, so bias the crop window up to keep ~57px of sky
    # above the fan instead of clipping its top feathers.
    lead_im = load_asset(lead[0], 500, lh, centering=(0.5, 0.25))
    img.paste(lead_im, (lx, ly))
    px = lx + 500
    draw.rectangle([px, ly, lx + lw, ly + lh], fill=GOLD)
    # black tag pill on the gold panel
    tag = lead[1]
    tag_w = draw.textlength(tag, font=F_TAG)
    draw.rectangle([px + 24, ly + 18, px + 24 + tag_w + 20, ly + 44], fill=BLACK)
    draw.text((px + 34, ly + 21), tag, font=F_TAG, fill=GOLD)
    tx = px + 24
    tw_text = lx + lw - 24 - tx
    y = draw_wrapped(draw, tx, ly + 54, lead[3], F_LEAD_HEAD, tw_text, BLACK,
                     40, max_lines=3)
    draw_wrapped(draw, tx, y + 10, lead[4], F_LEAD_BODY, tw_text, BLACK, 25,
                 max_lines=3)

    # --- Grid: remaining 6 stories, 3 columns x 2 rows, white cards ----
    grid_top = 424
    gap = 8
    col_w = (W - 48 - gap * 2) // 3  # 320
    row_h = 268
    # Per-story crop centering for the 100px banners: the 1.5:1 assets
    # (5, 7) and the 2.33:1 drone asset (3) are centre-cropped much
    # harder than the 3.0:1 ones, so bias the window to keep heads,
    # the handshake and the oil flares in frame.
    CENTERING = {3: (0.5, 0.6), 5: (0.5, 0.4), 7: (0.5, 0.45)}
    for i, story in enumerate(STORIES[1:]):
        n, tag, colour, headline, body = story
        cx = 24 + (i % 3) * (col_w + gap)
        cy = grid_top + (i // 3) * (row_h + gap)
        draw.rectangle([cx, cy, cx + col_w, cy + row_h], fill=CARD)
        # image banner across the top of the card
        if n == 2:
            # letterboxed: whole ship + bar chart visible, breathing room
            im = load_asset_contain(n, col_w, 100, SKY2)
        else:
            im = load_asset(n, col_w, 100,
                            centering=CENTERING.get(n, (0.5, 0.5)))
        img.paste(im, (cx, cy))
        # thick accent bar under the image
        draw.rectangle([cx, cy + 100, cx + col_w, cy + 106], fill=colour)
        # tag, headline, body on the white card -- roomy leading.
        # The headline block is vertically centred in the fixed
        # headline zone (cy+142 .. cy+202) so a one-line headline
        # (e.g. EGYPT) does not leave a visibly larger gap above the
        # body than a two-line one; the body always starts at cy+202.
        tag_block(draw, cx + 16, cy + 116, tag, colour)
        head_lines = wrap(draw, headline, F_HEAD, col_w - 32)[:2]
        hy = cy + 142 + (60 - len(head_lines) * 26) // 2
        for line in head_lines:
            draw.text((cx + 16, hy), line, font=F_HEAD, fill=INK)
            hy += 26
        draw_wrapped(draw, cx + 16, cy + 202, body, F_BODY, col_w - 32,
                     BODY, 19, max_lines=3)

    # --- Footer ---------------------------------------------------------
    fy = 974
    draw.rectangle([24, fy, W - 24, fy + 3], fill=GOLD)
    footer = ("Sources: Reuters, AP, CNN, UN News, Australian Government  |  "
              "Illustrations: AI-generated editorial art, not photographs")
    draw.text((24, fy + 10), footer, font=F_FOOT, fill=GREY)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    img.save(os.path.join(out_dir, "entry.png"), format="PNG", optimize=True)


if __name__ == "__main__":
    main()
