#!/usr/bin/env python3
"""Generate the entry image for the make.fun bounty
"Sum up 6 December's world news in one image".

Deterministic: no network, no clock, no randomness. Running this
script twice writes byte-identical PNG files.

Output: /output/entry.png when /output exists (the bounty harness),
otherwise output/entry.png next to this file.
"""

import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

# Colours (fixed)
PAPER = (247, 243, 234)
NAVY = (20, 33, 61)
INK = (24, 24, 24)
GREY = (90, 90, 90)
CARD = (255, 255, 255)
CARD_LINE = (210, 205, 192)
RED = (178, 34, 34)
TEAL = (0, 122, 110)
BLUE = (32, 90, 160)
AMBER = (176, 124, 0)
PURPLE = (104, 68, 160)
GREEN = (46, 125, 50)

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
SERIF_B = str(FONT_DIR / "DejaVuSerif-Bold.ttf")
SANS = str(FONT_DIR / "DejaVuSans.ttf")
SANS_B = str(FONT_DIR / "DejaVuSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap, deterministic."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_icon(draw, kind, cx, cy, r, colour):
    """Simple geometric icon inside a coloured circle."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=colour)
    w = (255, 255, 255)
    if kind == "chart":  # bars
        for i, h in enumerate((14, 24, 34)):
            x0 = cx - 18 + i * 13
            draw.rectangle([x0, cy + 16 - h, x0 + 8, cy + 16], fill=w)
    elif kind == "rain":  # drop
        draw.polygon([(cx, cy - 20), (cx + 13, cy + 2), (cx - 13, cy + 2)], fill=w)
        draw.ellipse([cx - 13, cy - 2, cx + 13, cy + 18], fill=w)
    elif kind == "burst":  # explosion / strike
        pts = []
        for i in range(12):
            ang = i * 30
            rad = 22 if i % 2 == 0 else 10
            pts.append((cx + rad * math.cos(math.radians(ang)),
                        cy + rad * math.sin(math.radians(ang))))
        draw.polygon(pts, fill=w)
    elif kind == "person":  # head + shoulders
        draw.ellipse([cx - 9, cy - 19, cx + 9, cy - 1], fill=w)
        draw.pieslice([cx - 17, cy - 2, cx + 17, cy + 24], 180, 360, fill=w)
    elif kind == "chip":  # AI chip
        draw.rectangle([cx - 14, cy - 14, cx + 14, cy + 14], outline=w, width=3)
        draw.rectangle([cx - 5, cy - 5, cx + 5, cy + 5], fill=w)
        for dx in (-18, 0, 18):
            draw.line([cx + dx, cy - 14, cx + dx, cy - 20], fill=w, width=3)
            draw.line([cx + dx, cy + 14, cx + dx, cy + 20], fill=w, width=3)
    elif kind == "flame":  # fire
        draw.polygon([(cx, cy - 21), (cx + 12, cy - 2), (cx + 15, cy + 10),
                      (cx + 7, cy + 18), (cx - 7, cy + 18), (cx - 15, cy + 10),
                      (cx - 12, cy - 2)], fill=w)
    elif kind == "sun":  # sun with rays
        draw.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=w)
        for i in range(8):
            ang = math.radians(i * 45)
            x0 = cx + 15 * math.cos(ang)
            y0 = cy + 15 * math.sin(ang)
            x1 = cx + 22 * math.cos(ang)
            y1 = cy + 22 * math.sin(ang)
            draw.line([(x0, y0), (x1, y1)], fill=w, width=3)


CARDS = [
    ("HORMUZ", "Five tankers burn in Hormuz",
     "Iran says five oil tankers exploded and caught fire in the "
     "Strait of Hormuz during ship-to-ship transfers; a US F-16 went "
     "down nearby, its pilot rescued.",
     "5 tankers ablaze", "burst", RED),
    ("POLITICS", "Schumer to retire in 2028",
     "Senate Democratic leader Chuck Schumer, 76, will not seek "
     "re-election, ending a nearly 50-year career: \"It's time to "
     "pass the torch.\"",
     "Nearly 50 years in Congress", "person", BLUE),
    ("GAZA", "Israel says Hamas chief killed",
     "Israel says a strike in Gaza killed Hamas's military chief; "
     "six people were reported dead in the attack.",
     "6 killed in strike", "burst", PURPLE),
    ("CHINA", "26 killed in Fujian tunnel fire",
     "A truck caught fire inside a highway tunnel in Fujian, "
     "killing 26 people in China's deadliest tunnel fire in "
     "decades.",
     "26 dead", "flame", AMBER),
    ("TECH / AI", "AI models find encryption flaws",
     "OpenAI and Anthropic say their unreleased AI models "
     "independently found weaknesses in the maths behind internet "
     "encryption.",
     "2 labs, same warning", "chip", TEAL),
    ("AUSTRALIA", "Australia swelters past 40C",
     "A severe heatwave pushed temperatures above 40C across several "
     "Australian states, with serious bushfire warnings issued.",
     "40C+ heatwave", "sun", GREEN),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- Masthead ---
    d.rectangle([0, 0, W, 168], fill=NAVY)
    d.text((48, 22), "THE WORLD IN ONE PAGE", font=font(SANS_B, 26),
           fill=(255, 214, 90))
    d.text((48, 54), "Sunday 6 December 2026", font=font(SERIF_B, 50),
           fill=(255, 255, 255))
    d.text((48, 124), "Six stories that defined the day  |  World news, 6 Dec 2026",
           font=font(SANS, 24), fill=(200, 208, 224))
    # date badge, right side
    d.rectangle([828, 28, 976, 140], outline=(255, 214, 90), width=3)
    d.text((902, 44), "6", font=font(SERIF_B, 56), fill=(255, 255, 255),
           anchor="ma")
    d.text((902, 106), "DEC 2026", font=font(SANS_B, 20),
           fill=(255, 214, 90), anchor="ma")

    # --- Cards: 2 columns x 3 rows ---
    margin, gap = 32, 16
    cw = (W - 2 * margin - gap) // 2
    ch = 252
    top0 = 184
    for i, (tag, head, body, stat, icon, colour) in enumerate(CARDS):
        row, col = divmod(i, 2)
        x0 = margin + col * (cw + gap)
        y0 = top0 + row * (ch + gap)
        x1, y1 = x0 + cw, y0 + ch
        d.rectangle([x0, y0, x1, y1], fill=CARD, outline=CARD_LINE, width=2)
        d.rectangle([x0, y0, x1, y0 + 8], fill=colour)
        # icon
        draw_icon(d, icon, x0 + 52, y0 + 62, 30, colour)
        # tag + headline
        d.text((x0 + 96, y0 + 26), tag, font=font(SANS_B, 20), fill=colour)
        for j, line in enumerate(wrap(d, head, font(SANS_B, 27), cw - 112)):
            d.text((x0 + 96, y0 + 52 + j * 32), line, font=font(SANS_B, 27),
                   fill=INK)
        # body
        by = y0 + 118
        for j, line in enumerate(wrap(d, body, font(SANS, 20), cw - 40)):
            d.text((x0 + 20, by + j * 23), line, font=font(SANS, 20),
                   fill=(52, 52, 52))
        # stat strip
        d.rectangle([x0, y1 - 38, x1, y1], fill=(244, 241, 234))
        d.text((x0 + 20, y1 - 30), stat, font=font(SANS_B, 21), fill=colour)

    # --- Footer (single line, inside the canvas) ---
    fy = 192 + 3 * ch + 2 * gap + 18
    d.text((48, fy), "Sources: Jiji Press  •  Reuters  •  NYT  •  CGTN  •  AP  —  all events Sun 6 Dec 2026",
           font=font(SANS, 18), fill=GREY)

    out = Path(__file__).resolve().parent / "entry.png"
    img.save(out, format="PNG")
    print(f"Wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
