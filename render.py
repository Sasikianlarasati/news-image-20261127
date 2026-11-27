#!/usr/bin/env python3
"""Draw the 27 Nov 2026 news-image entry, 1024x1024.

Fresh design for this edition: masthead, one lead panel with a market
chip, eight numbered story tiles in two columns, and an "also today"
strip. Stories verified against live reporting on 27 Nov 2026
(Reuters, AP, CNN, The Times, BBC).
"""
from PIL import Image, ImageDraw, ImageFont

CANVAS = (1024, 1024)
INK_BG = (10, 15, 26)
PANEL_BG = (20, 30, 50)
TILE_BG = (24, 37, 60)
PAPER = (236, 239, 246)
GREY = (165, 176, 195)
GOLD = (242, 183, 5)
CRIMSON = (228, 87, 46)
JADE = (46, 196, 182)
SKY = (91, 141, 239)
VIOLET = (168, 130, 245)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def load(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


KICKER = load("DejaVuSans-Bold.ttf", 20)
DATE = load("DejaVuSans-Bold.ttf", 54)
WEEKDAY = load("DejaVuSans.ttf", 22)
LEAD_TAG = load("DejaVuSans-Bold.ttf", 18)
LEAD_HEAD = load("DejaVuSans-Bold.ttf", 29)
LEAD_BODY = load("DejaVuSans.ttf", 19)
CHIP = load("DejaVuSans-Bold.ttf", 17)
NUM = load("DejaVuSans-Bold.ttf", 16)
TILE_TAG = load("DejaVuSans-Bold.ttf", 14)
TILE_HEAD = load("DejaVuSans-Bold.ttf", 19)
TILE_BODY = load("DejaVuSans.ttf", 16)
ALSO_TAG = load("DejaVuSans-Bold.ttf", 15)
ALSO_BODY = load("DejaVuSans.ttf", 15)
CREDIT = load("DejaVuSans.ttf", 13)

page = Image.new("RGB", CANVAS, INK_BG)
pen = ImageDraw.Draw(page)


def flow(text, face, max_w):
    """Split text into lines that fit max_w pixels."""
    out = []
    for chunk in text.split("\n"):
        current = ""
        for word in chunk.split():
            trial = (current + " " + word).strip()
            if pen.textlength(trial, font=face) <= max_w:
                current = trial
            else:
                if current:
                    out.append(current)
                current = word
        if current:
            out.append(current)
    return out


def para(x, y, lines, face, colour, step):
    for row in lines:
        pen.text((x, y), row, font=face, fill=colour)
        y += step
    return y


# ---------- masthead ----------
pen.text((36, 22), "THE WORLD IN ONE PAGE", font=KICKER, fill=GOLD)
pen.text((36, 48), "27 NOVEMBER 2026", font=DATE, fill=PAPER)
wd = "FRIDAY"
pen.text((1024 - 36 - pen.textlength(wd, font=WEEKDAY), 34),
         wd, font=WEEKDAY, fill=GREY)
pen.text((1024 - 36 - pen.textlength("make.fun · news-image-20261127",
         font=CREDIT), 64), "make.fun · news-image-20261127",
         font=CREDIT, fill=GREY)
pen.rectangle([0, 104, 1024, 107], fill=GOLD)

# ---------- lead ----------
LX, LY, LW, LH = 36, 124, 952, 168
pen.rounded_rectangle([LX, LY, LX + LW, LY + LH], radius=14, fill=PANEL_BG)
pen.rectangle([LX, LY + 14, LX + 6, LY + LH - 14], fill=CRIMSON)
pen.text((LX + 26, LY + 13), "LEAD  •  SAUDI ARABIA", font=LEAD_TAG,
         fill=CRIMSON)
lead_head = "Houthis hit Aramco refinery — worker killed"
y = para(LX + 26, LY + 40, flow(lead_head, LEAD_HEAD, LW - 52),
         LEAD_HEAD, PAPER, 35)
lead_body = ("A projectile strikes the Jazan refinery, a day after the "
             "kingdom's largest refinery at Ras Tanura was hit. The "
             "Saudi-led coalition destroys a launch site in Hodeidah.")
para(LX + 26, y + 5, flow(lead_body, LEAD_BODY, LW - 52),
     LEAD_BODY, GREY, 25)
chip = "BRENT $96.19"
cw = pen.textlength(chip, font=CHIP) + 28
pen.rounded_rectangle([LX + LW - cw - 16, LY + 13, LX + LW - 16, LY + 41],
                      radius=8, fill=GOLD)
pen.text((LX + LW - cw - 2, LY + 17), chip, font=CHIP, fill=INK_BG)

# ---------- eight numbered tiles ----------
tiles = [
    ("EGYPT", CRIMSON,
     "Cairo tanker inferno kills 31",
     "Fuel tanker overturns on the Ring Road in Giza; 27 vehicles burn "
     "and the driver is arrested."),
    ("UKRAINE", JADE,
     "Ballistic missiles hit Kyiv",
     "Seven wounded as a shopping centre and two buildings are struck; "
     "Zelenskiy warns of a new mass strike."),
    ("UNITED KINGDOM", SKY,
     "Migration falls to a 30-year low",
     "Net migration 77,000 in the year to June — down 92% from the 2023 "
     "peak of 944,000, ONS says."),
    ("GULF", GOLD,
     "Two tankers hit by mines off Oman",
     "Iran reports naval mines struck two oil tankers near Khasab port, "
     "setting one vessel ablaze."),
    ("MARKETS", JADE,
     "Stocks slide as tariffs bite",
     "World shares fall as new Trump tariffs rattle markets and the AI "
     "rally fades; oil holds near $96."),
    ("NORTH KOREA", VIOLET,
     "Kim: nuclear arms 'irreversible'",
     "Kim Jong Un declares the arsenal permanent and accuses the US of "
     "escalating hostility."),
    ("EUROPE", SKY,
     "EU split over $49bn Ukraine loan",
     "Leaders at odds over funding Kyiv as Washington approves a $621.9m "
     "arms package for Ukraine."),
    ("FRANCE", GOLD,
     "Depardieu ordered to stand trial",
     "Actor Gérard Depardieu to face trial over assault and sexual "
     "assault allegations."),
]
TX, TY = 36, 304
TW, TH, TG = 466, 118, 20
for n, (tag, colour, head, body) in enumerate(tiles, start=1):
    tx = TX + (n - 1) % 2 * (TW + TG)
    ty = TY + (n - 1) // 2 * (TH + 11)
    pen.rounded_rectangle([tx, ty, tx + TW, ty + TH], radius=12,
                          fill=TILE_BG)
    pen.rectangle([tx, ty + 12, tx + 5, ty + TH - 12], fill=colour)
    pen.text((tx + 18, ty + 9), f"{n:02d}", font=NUM, fill=colour)
    pen.text((tx + 52, ty + 9), tag, font=TILE_TAG, fill=colour)
    y = para(tx + 18, ty + 33, flow(head, TILE_HEAD, TW - 36),
             TILE_HEAD, PAPER, 23)
    para(tx + 18, y + 3, flow(body, TILE_BODY, TW - 36),
         TILE_BODY, GREY, 20)

# ---------- also today ----------
AX, AY, AW = 36, 824, 952
pen.text((AX, AY), "ALSO TODAY", font=ALSO_TAG, fill=GOLD)
also = [
    "Bangkok oil facility blast injures at least nine people.",
    "DR Congo Ebola cases pass 12,000, health officials say.",
    "Severe weather disrupts Thanksgiving travel across the US.",
]
y = AY + 25
for item in also:
    pen.text((AX, y), "•", font=ALSO_BODY, fill=GOLD)
    y = para(AX + 18, y, flow(item, ALSO_BODY, AW - 18),
             ALSO_BODY, GREY, 20)
    y += 3
pen.rectangle([0, 1006, 1024, 1024], fill=(13, 22, 40))
pen.text((36, 1009), "Sources: Reuters  •  AP  •  CNN  •  The Times  •  BBC",
         font=CREDIT, fill=GREY)

OUT = "/home/hatch/workspace/makefun/news-image-20261127/entry.png"
page.save(OUT)
print("saved", OUT, page.size)
