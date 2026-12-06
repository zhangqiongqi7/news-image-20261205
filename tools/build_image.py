#!/usr/bin/env python3
"""Draw the entry picture for the make.fun bounty
"Sum up 5 December's world news in one image" (news-image-20261205).

The picture is a one-page newspaper front page for Saturday
5 December 2026. It carries eight stories that were first reported
that day, one row each, with a coloured number badge, a section tag,
a headline and one faithful summary line. The drawing is done with
PIL and system fonts, so every letter lands exactly where it should
and stays readable even when the page is shown small.

Usage, from the repository root:

    python3 tools/build_image.py

It writes assets/news-20261205.png (1024 by 1024, under 1 MiB).
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(HERE)
OUT_PATH = os.path.join(REPO_ROOT, "assets", "news-20261205.png")

PAGE_W, PAGE_H = 1024, 1024
MASTHEAD_H = 168
STORY_H = 100

COLOURS = {
    "navy": (13, 40, 68),
    "gold": (230, 180, 70),
    "paper": (255, 255, 255),
    "ink": (16, 22, 30),
    "body": (68, 78, 90),
    "stripe": (240, 243, 247),
    "divider": (212, 218, 226),
    "caption": (108, 118, 130),
    "haze": (176, 194, 214),
}

# Eight stories, each first reported on 5 December 2026.
# (section, headline, one-line summary, badge colour)
STORIES = [
    ("CHINA",
     "Tunnel fire in China kills 26",
     "A truck caught fire in a Fujian tunnel; 26 people died and the driver was detained.",
     (178, 58, 40)),
    ("PAKISTAN",
     "Gunmen storm Pakistan mine, seize hostages",
     "Militants hit Barrick's Reko Diq site; eight killed, dozens held, 950 rescued.",
     (26, 110, 72)),
    ("WHITE HOUSE",
     "Trump names Waltz press secretary",
     "UN envoy Mike Waltz will take the podium on Jan. 1 after the Signal chat row.",
     (34, 82, 160)),
    ("SPACE",
     "China's Tianwen-2 grabs asteroid samples",
     "The probe touched asteroid 2016 HO3 at 11:59 a.m. Beijing time, a first for China.",
     (104, 60, 158)),
    ("MIDDLE EAST",
     "Saudi coalition vows 'decisive response'",
     "The coalition announces a military operation after Houthi missiles hit Riyadh and a Red Sea port.",
     (12, 118, 118)),
    ("AFRICA",
     "Gambia votes as Barrow seeks third term",
     "Voters drop marbles into drums in a presidential poll; Barrow is favoured to win.",
     (188, 106, 12)),
    ("TECHNOLOGY",
     "MI6 chief warns of AI 'catastrophic risks'",
     "Blaise Metreweli urges AI crisis hotlines with China at the Doha Forum.",
     (88, 88, 108)),
    ("DEFENCE",
     "Hegseth: $1.5T defence budget 'bare minimum'",
     "The defence chief urges Congress to fund Trump's $1.5 trillion Pentagon request.",
     (28, 88, 58)),
]

FONT_FILES = {
    ("bold",): [
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ],
    ("regular",): [
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ],
}


def load_typeface(style, size):
    """First usable system font for the style, else PIL's built-in."""
    for path in FONT_FILES[(style,)]:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def draw_masthead(draw, fonts):
    """Dark blue band: kicker, big date, day line, gold rule."""
    draw.rectangle([0, 0, PAGE_W, MASTHEAD_H], fill=COLOURS["navy"])
    draw.text((36, 24), "THE WORLD IN ONE IMAGE",
              font=fonts["kicker"], fill=COLOURS["gold"])
    draw.text((34, 54), "5 DECEMBER 2026",
              font=fonts["date"], fill=COLOURS["paper"])
    draw.text((36, 132), "SATURDAY  \u00b7  EIGHT STORIES FROM AROUND THE WORLD",
              font=fonts["standfirst"], fill=COLOURS["haze"])
    draw.rectangle([0, MASTHEAD_H, PAGE_W, MASTHEAD_H + 4],
                   fill=COLOURS["gold"])


def draw_story(draw, fonts, position, story):
    """One row: numbered badge, section tag, headline, summary."""
    section, headline, summary, badge = story
    top = MASTHEAD_H + 4 + position * STORY_H
    if position % 2:
        draw.rectangle([0, top, PAGE_W, top + STORY_H],
                       fill=COLOURS["stripe"])
    draw.rounded_rectangle([28, top + 21, 84, top + 77], radius=10,
                           fill=badge)
    numeral = str(position + 1)
    box = draw.textbbox((0, 0), numeral, font=fonts["numeral"])
    draw.text((56 - (box[2] - box[0]) / 2,
               top + 21 + (56 - (box[3] - box[1])) / 2 - 2),
              numeral, font=fonts["numeral"], fill=COLOURS["paper"])
    draw.text((106, top + 13), section, font=fonts["tag"], fill=badge)
    draw.text((104, top + 36), headline, font=fonts["headline"],
              fill=COLOURS["ink"])
    draw.text((104, top + 68), summary, font=fonts["summary"],
              fill=COLOURS["body"])
    if position < len(STORIES) - 1:
        draw.line([(28, top + STORY_H), (PAGE_W - 28, top + STORY_H)],
                  fill=COLOURS["divider"], width=1)


def draw_source_line(draw, fonts):
    """Centred credit line under the last story row."""
    line = ("Sources: CNA \u00b7 Al Jazeera \u00b7 Xinhua \u00b7 Al Arabiya "
            "\u00b7 Reuters \u2014 all events reported on 5 Dec 2026")
    box = draw.textbbox((0, 0), line, font=fonts["credit"])
    draw.text(((PAGE_W - (box[2] - box[0])) / 2,
               MASTHEAD_H + 4 + len(STORIES) * STORY_H + 14),
              line, font=fonts["credit"], fill=COLOURS["caption"])


def render_page():
    """Compose the whole front page and hand back the image."""
    page = Image.new("RGB", (PAGE_W, PAGE_H), COLOURS["paper"])
    draw = ImageDraw.Draw(page)
    fonts = {
        "kicker": load_typeface("bold", 23),
        "date": load_typeface("bold", 66),
        "standfirst": load_typeface("regular", 24),
        "tag": load_typeface("bold", 17),
        "headline": load_typeface("bold", 27),
        "summary": load_typeface("regular", 19),
        "numeral": load_typeface("bold", 28),
        "credit": load_typeface("regular", 17),
    }
    draw_masthead(draw, fonts)
    for position, story in enumerate(STORIES):
        draw_story(draw, fonts, position, story)
    draw_source_line(draw, fonts)
    return page


def main():
    page = render_page()
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    page.save(OUT_PATH, format="PNG", optimize=True)
    size = os.path.getsize(OUT_PATH)
    print("wrote %s (%dx%d, %d bytes)" % (OUT_PATH, PAGE_W, PAGE_H, size))
    if size > 1024 * 1024:
        raise SystemExit("image is over the 1 MiB limit!")


if __name__ == "__main__":
    main()
