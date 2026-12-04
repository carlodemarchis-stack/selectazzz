#!/usr/bin/env python3
"""Instagram story flyer (1080x1920) in the Selectazzz/Tono style. Edit the TEXT block and
PHOTO, run, and the JPG lands in flyers/ (gitignored). Needs Pillow; Righteous comes from
tools/.cache (make_og.py fetches it)."""
import pathlib, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
PHOTO = ROOT / "research/ig/flyer/s33.jpg"          # Carlo at Tono Metzger, story of 27 Feb 2026
OUT = ROOT / "flyers/2026-11-26-story.jpg"
KICKER = "QUESTA SERA"
SUB = "con Carlo De Marchis"
CAPS = ["UN PERCORSO MUSICALE CHE PASSA", "PER LE TANTE STRADE DEL FUNK", "E QUALCHE MIA NEW TRACK"]
WHEN = "dalle 19:00"
WHERE = "GIOVEDÌ 26 NOVEMBRE · TONO METZGER"
ADDR = "via Catania 45b, Torino"

W, H = 1080, 1920
CREAM, YELLOW, WHITE = (243, 230, 196), (239, 226, 162), (255, 248, 234)
RIGHTEOUS = str(ROOT / "tools/.cache/Righteous-Regular.ttf")
HN = "/System/Library/Fonts/HelveticaNeue.ttc"

im = Image.open(PHOTO).convert("RGB").resize((W, H), Image.LANCZOS)
# Top and bottom: blurred hard enough to erase the story's own text and stickers, then darkened;
# they fade into the sharp photo around Carlo.
from PIL import ImageEnhance
soft = ImageEnhance.Brightness(im.filter(ImageFilter.GaussianBlur(48))).enhance(0.32)
mask = Image.new("L", (W, H), 0)
for y in range(H):
    if y < 700:    a = 255
    elif y < 860:  a = int(255 * (860 - y) / 160)
    elif y < 1180: a = 0
    elif y < 1420: a = int(255 * (y - 1180) / 240)
    else:          a = 255
    mask.paste(a, (0, y, W, y + 1))
im = Image.composite(soft, im, mask)
# a touch of warmth over everything, like the Tono flyers
im = Image.blend(im, Image.new("RGB", (W, H), (60, 40, 25)), 0.08)
d = ImageDraw.Draw(im)

def text(s, font, y, fill, shadow=True, tracking=0):
    w = sum(d.textlength(ch, font=font) for ch in s) + tracking * (len(s) - 1)
    x = (W - w) / 2
    if shadow:
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh); xx = x
        for ch in s:
            sd.text((xx, y + 4), ch, font=font, fill=(0, 0, 0, 170)); xx += sd.textlength(ch, font=font) + tracking
        sh = sh.filter(ImageFilter.GaussianBlur(7)); im.paste(sh, (0, 0), sh)
    xx = x
    for ch in s:
        d.text((xx, y), ch, font=font, fill=fill); xx += d.textlength(ch, font=font) + tracking

text(KICKER, ImageFont.truetype(HN, 38, index=1), 300, YELLOW, tracking=6)
text("selectazzz", ImageFont.truetype(RIGHTEOUS, 196), 348, CREAM, tracking=-4)
text(SUB, ImageFont.truetype(HN, 62, index=1), 580, WHITE)
caps = ImageFont.truetype(HN, 44, index=1)
for i, line in enumerate(CAPS):
    text(line, caps, 1300 + i * 56, YELLOW)
text(WHEN, ImageFont.truetype(RIGHTEOUS, 150), 1478, CREAM)
text(WHERE, ImageFont.truetype(HN, 34, index=1), 1650, WHITE, tracking=2)
text(ADDR, ImageFont.truetype(HN, 32, index=0), 1696, (225, 214, 186))
OUT.parent.mkdir(exist_ok=True)
im.save(OUT, quality=92)
print(OUT)
