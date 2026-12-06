"""Draw the 6 December 2026 world-news front page (1024x1024 PNG).

Deterministic: no network, no clock, no randomness. The picture is a
newspaper front page: a navy masthead with the date, then six story
cards in a 2x3 grid, each with a coloured top bar, a round icon, a
category label, a headline, a short body and a coloured stat line,
plus a sources footer.

Usage: python3 draw_entry.py [output.png]
Default output is drawn.png in the current directory.
"""

import math
import sys

from PIL import Image, ImageDraw, ImageFont

WIDTH = 1024
HEIGHT = 1024

CREAM = (247, 243, 232)
NAVY = (26, 35, 64)
GOLD = (212, 175, 55)
WHITE = (255, 255, 255)
INK = (20, 20, 20)
CARD_EDGE = (210, 205, 190)
FOOTER_GREY = (100, 95, 80)

SERIF_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    lines = []
    for paragraph in text.split("\n"):
        words = paragraph.split(" ")
        line = ""
        for word in words:
            trial = word if not line else line + " " + word
            if draw.textlength(trial, font=fnt) <= max_width:
                line = trial
            else:
                if line:
                    lines.append(line)
                line = word
        if line:
            lines.append(line)
    return lines


def star_points(cx, cy, outer, inner, points):
    pts = []
    step = math.pi / points
    for i in range(points * 2):
        radius = outer if i % 2 == 0 else inner
        angle = -math.pi / 2 + i * step
        pts.append((cx + radius * math.cos(angle), cy + radius * math.sin(angle)))
    return pts


def draw_icon(draw, kind, cx, cy, colour):
    draw.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], fill=colour)
    if kind == "compass":
        draw.polygon(star_points(cx, cy, 21, 6, 4), fill=WHITE)
    elif kind == "person":
        draw.ellipse([cx - 9, cy - 17, cx + 9, cy + 1], fill=WHITE)
        draw.chord([cx - 17, cy + 2, cx + 17, cy + 26], 180, 360, fill=WHITE)
    elif kind == "star":
        draw.polygon(star_points(cx, cy, 21, 8, 5), fill=WHITE)
    elif kind == "flame":
        draw.polygon(
            [
                (cx - 13, cy + 15),
                (cx - 15, cy + 4),
                (cx - 11, cy - 6),
                (cx - 4, cy - 12),
                (cx - 1, cy - 20),
                (cx + 3, cy - 12),
                (cx + 9, cy - 4),
                (cx + 13, cy + 5),
                (cx + 12, cy + 15),
            ],
            fill=WHITE,
        )
    elif kind == "chip":
        draw.rectangle([cx - 13, cy - 13, cx + 13, cy + 13], outline=WHITE, width=3)
        draw.rectangle([cx - 5, cy - 5, cx + 5, cy + 5], fill=WHITE)
        for dx in (-7, 0, 7):
            draw.line([cx + dx, cy - 20, cx + dx, cy - 13], fill=WHITE, width=3)
            draw.line([cx + dx, cy + 13, cx + dx, cy + 20], fill=WHITE, width=3)
        for dy in (-7, 0, 7):
            draw.line([cx - 20, cy + dy, cx - 13, cy + dy], fill=WHITE, width=3)
            draw.line([cx + 13, cy + dy, cx + 20, cy + dy], fill=WHITE, width=3)
    elif kind == "sun":
        draw.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=WHITE)
        for i in range(8):
            angle = i * math.pi / 4
            x0 = cx + 14 * math.cos(angle)
            y0 = cy + 14 * math.sin(angle)
            x1 = cx + 21 * math.cos(angle)
            y1 = cy + 21 * math.sin(angle)
            draw.line([x0, y0, x1, y1], fill=WHITE, width=3)


STORIES = [
    {
        "icon": "compass",
        "colour": (176, 58, 46),
        "category": "HORMUZ",
        "headline": "Five tankers burn in Hormuz",
        "body": "Iran says five oil tankers exploded and caught fire in the "
        "Strait of Hormuz during ship-to-ship transfers; a US F-16 went "
        "down nearby, its pilot rescued.",
        "stat": "5 tankers ablaze",
    },
    {
        "icon": "person",
        "colour": (46, 95, 163),
        "category": "POLITICS",
        "headline": "Schumer to retire in 2028",
        "body": "Senate Democratic leader Chuck Schumer, 76, will not seek "
        "re-election, ending a nearly 50-year career: \"It's time to pass "
        "the torch.\"",
        "stat": "Nearly 50 years in Congress",
    },
    {
        "icon": "star",
        "colour": (106, 63, 160),
        "category": "GAZA",
        "headline": "Israel says Hamas chief killed",
        "body": "Israel says a strike in Gaza killed Hamas's military chief; "
        "six people were reported dead in the attack.",
        "stat": "6 killed in strike",
    },
    {
        "icon": "flame",
        "colour": (176, 132, 16),
        "category": "CHINA",
        "headline": "26 killed in Fujian tunnel fire",
        "body": "A truck caught fire inside a highway tunnel in Fujian, "
        "killing 26 people in China's deadliest tunnel fire in decades.",
        "stat": "26 dead",
    },
    {
        "icon": "chip",
        "colour": (15, 118, 110),
        "category": "TECH / AI",
        "headline": "AI models find encryption flaws",
        "body": "OpenAI and Anthropic say their unreleased AI models "
        "independently found weaknesses in the maths behind internet "
        "encryption.",
        "stat": "2 labs, same warning",
    },
    {
        "icon": "sun",
        "colour": (46, 125, 50),
        "category": "AUSTRALIA",
        "headline": "Australia swelters past 40C",
        "body": "A severe heatwave pushed temperatures above 40C across "
        "several Australian states, with serious bushfire warnings issued.",
        "stat": "40C+ heatwave",
    },
]


def draw_masthead(draw):
    draw.rectangle([0, 0, WIDTH, 168], fill=NAVY)
    kicker = font(SANS_BOLD, 27)
    draw.text((48, 22), "THE WORLD IN ONE PAGE", font=kicker, fill=GOLD)
    headline = font(SERIF_BOLD, 56)
    draw.text((48, 54), "Sunday 6 December 2026", font=headline, fill=WHITE)
    subline = font(SANS, 23)
    draw.text(
        (48, 124),
        "Six stories that defined the day  |  World news, 6 Dec 2026",
        font=subline,
        fill=WHITE,
    )
    draw.rectangle([838, 26, 976, 142], outline=GOLD, width=3)
    day = font(SERIF_BOLD, 60)
    text = "6"
    w = draw.textlength(text, font=day)
    draw.text((907 - w / 2, 34), text, font=day, fill=WHITE)
    month = font(SANS_BOLD, 22)
    text = "DEC 2026"
    w = draw.textlength(text, font=month)
    draw.text((907 - w / 2, 104), text, font=month, fill=GOLD)


def draw_card(draw, story, x, y):
    card_w = 468
    card_h = 224
    colour = story["colour"]
    draw.rectangle([x, y, x + card_w, y + card_h], fill=WHITE, outline=CARD_EDGE)
    draw.rectangle([x, y, x + card_w, y + 8], fill=colour)
    draw_icon(draw, story["icon"], x + 54, y + 58, colour)
    label = font(SANS_BOLD, 21)
    draw.text((x + 104, y + 24), story["category"], font=label, fill=colour)
    head = font(SANS_BOLD, 30)
    lines = wrap(draw, story["headline"], head, card_w - 128)
    hy = y + 50
    for line in lines:
        draw.text((x + 104, hy), line, font=head, fill=INK)
        hy += 35
    body = font(SANS, 19)
    lines = wrap(draw, story["body"], body, card_w - 48)
    by = y + 128
    for line in lines:
        draw.text((x + 24, by), line, font=body, fill=INK)
        by += 23
    stat = font(SANS_BOLD, 23)
    draw.text((x + 8, y + card_h + 6), story["stat"], font=stat, fill=colour)


def draw_page():
    image = Image.new("RGB", (WIDTH, HEIGHT), CREAM)
    draw = ImageDraw.Draw(image)
    draw_masthead(draw)
    left = 32
    right = 524
    tops = [184, 442, 700]
    for row, top in enumerate(tops):
        draw_card(draw, STORIES[row * 2], left, top)
        draw_card(draw, STORIES[row * 2 + 1], right, top)
    footer = font(SANS, 19)
    draw.text(
        (32, 970),
        "Sources: Jiji Press  \u2022  Reuters  \u2022  NYT  \u2022  CGTN  \u2022  AP  "
        "\u2014  all events Sun 6 Dec 2026",
        font=footer,
        fill=FOOTER_GREY,
    )
    return image


def main():
    output = sys.argv[1] if len(sys.argv) > 1 else "drawn.png"
    image = draw_page()
    image.save(output, format="PNG")
    print("wrote " + output)


if __name__ == "__main__":
    main()
