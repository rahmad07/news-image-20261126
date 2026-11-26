#!/usr/bin/env python3
"""Generate entry.png: 'The World' newspaper front page for Thursday 26 November 2026.

Draws the whole page with Pillow: masthead, date line, lead story with a
small cargo-port illustration, three secondary stories, an 'also today'
strip and a footer. No network, no external assets, fully deterministic.
Run: python3 generate.py  -> writes entry.png next to this script.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 236)
INK = (20, 20, 20)
RED = (158, 27, 27)
GRAY = (96, 92, 84)
SKY = (178, 198, 216)
SEA = (46, 84, 112)
NAVY = (38, 58, 86)
RUST = (178, 84, 48)
SAND = (214, 196, 158)
GREEN = (96, 128, 96)
SUN = (240, 214, 130)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

M = 46
CW = W - 2 * M  # 932


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Split text into lines that fit max_w pixels."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_text(draw, text, max_w, max_lines, start, path, minimum=16):
    """Largest font size (down from start) whose wrap fits max_lines."""
    size = start
    while size > minimum:
        fnt = font(path, size)
        lines = wrap(draw, text, fnt, max_w)
        if len(lines) <= max_lines:
            return fnt, lines
        size -= 1
    fnt = font(path, size)
    return fnt, wrap(draw, text, fnt, max_w)


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, y, weight=1):
    draw.rectangle([M, y, W - M, y + weight - 1], fill=INK)


def draw_port(draw, x, y, w, h):
    """Small stylised cargo-port scene for the lead story."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    draw.ellipse([x + w - 88, y + 12, x + w - 48, y + 52], fill=SUN)
    # two dock cranes, dark silhouettes
    for cx in (x + 90, x + 210):
        draw.rectangle([cx, y + 22, cx + 5, y + h - 38], fill=NAVY)
        draw.rectangle([cx - 34, y + 26, cx + 62, y + 31], fill=NAVY)
        draw.line([cx + 52, y + 31, cx + 52, y + 52], fill=NAVY, width=2)
    # sea
    draw.rectangle([x, y + h - 40, x + w, y + h], fill=SEA)
    draw.line([x + 20, y + h - 28, x + 150, y + h - 28], fill=(255, 255, 255), width=2)
    draw.line([x + w - 260, y + h - 18, x + w - 60, y + h - 18], fill=(255, 255, 255), width=2)
    # ship hull
    draw.polygon(
        [(x + 300, y + h - 40), (x + 640, y + h - 40),
         (x + 610, y + h - 8), (x + 330, y + h - 8)],
        fill=NAVY,
    )
    # containers on deck
    cols = [RUST, SAND, GREEN, RUST, SAND]
    for i, col in enumerate(cols):
        draw.rectangle(
            [x + 330 + i * 56, y + h - 74, x + 330 + i * 56 + 50, y + h - 42],
            fill=col, outline=INK,
        )
    # containers on the dock, left side
    for i, col in enumerate([SAND, GREEN, RUST]):
        draw.rectangle(
            [x + 24 + i * 62, y + h - 66, x + 24 + i * 62 + 56, y + h - 40],
            fill=col, outline=INK,
        )


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- masthead -------------------------------------------------------
    mast = font(SERIF_B, 96)
    d.text((W / 2, 22), "The World", font=mast, fill=INK, anchor="ma")
    rule(d, 138, 4)
    rule(d, 148, 1)

    # --- date line ------------------------------------------------------
    date_fnt = font(SANS_B, 21)
    d.text((M, 160), "Thursday, 26 November 2026", font=date_fnt, fill=INK)
    right = "WORLD EDITION"
    d.text((W - M, 160), right, font=date_fnt, fill=INK, anchor="ra")
    rule(d, 194, 1)

    # --- lead story -----------------------------------------------------
    y = 212
    kick = font(SANS_B, 22)
    d.text((M, y), "TRADE  ·  TARIFFS", font=kick, fill=RED)
    y += 34
    head_fnt, head_lines = fit_text(
        d, "Trump Unveils New Tariffs on 14 Trading Partners", CW, 2, 58, SERIF_B
    )
    y = draw_lines(d, head_lines, M, y, head_fnt, INK, int(head_fnt.size * 1.08))
    y += 10
    body_fnt, body_lines = fit_text(
        d,
        "President Trump announced a new round of tariffs on 14 major trading "
        "partners, accusing them of flooding world markets with excess factory "
        "output. China warned it could retaliate, while US markets steadied "
        "into the Thanksgiving holiday.",
        CW, 4, 25, SERIF,
    )
    y = draw_lines(d, body_lines, M, y, body_fnt, INK, int(body_fnt.size * 1.32))
    y += 14
    draw_port(d, M, y, CW, 96)
    y += 96 + 12
    rule(d, y, 4)
    y += 10
    rule(d, y, 1)
    y += 14

    # --- secondary stories, three columns -------------------------------
    col_w = 296
    gap = 22
    cols = [
        ("UKRAINE WAR",
         "Zelensky Warns of New Massive Russian Strike",
         "Kyiv says Russia is readying a new mass strike on its power grid, "
         "after overnight missiles hit the capital and two grain ships near Odesa."),
        ("TECHNOLOGY",
         "Memory Chip Shortage Triples RAM Prices",
         "A severe DDR4 and DDR5 shortage, driven by AI data-centre demand "
         "and panic buying, has tripled some RAM kit prices in just a few "
         "months."),
        ("CULTURE",
         "Macy's Parade Turns 100",
         "The 100th Macy's Thanksgiving Day Parade marched through New York "
         "City \u2014 a century of giant balloons, floats and marching bands."),
    ]
    top = y
    col_bottom = top
    for i, (kicker, headline, summary) in enumerate(cols):
        x = M + i * (col_w + gap)
        yy = top
        d.text((x, yy), kicker, font=font(SANS_B, 18), fill=RED)
        yy += 28
        hf, hl = fit_text(d, headline, col_w, 3, 28, SERIF_B)
        yy = draw_lines(d, hl, x, yy, hf, INK, int(hf.size * 1.12))
        yy += 8
        sf, sl = fit_text(d, summary, col_w, 5, 20, SERIF)
        yy = draw_lines(d, sl, x, yy, sf, INK, int(sf.size * 1.3))
        col_bottom = max(col_bottom, yy)
    # vertical dividers between columns, sized to the tallest column
    for i in (1, 2):
        vx = M + i * col_w + (i - 1) * gap + gap // 2
        d.line([vx, top, vx, col_bottom], fill=(200, 194, 182), width=1)

    y = col_bottom + 12
    rule(d, y, 1)
    y += 12

    # --- also today -----------------------------------------------------
    # Squeezes to fit the space left above the footer: tighter leading
    # first, then drops items from the end if it still does not fit.
    d.text((M, y), "ALSO TODAY", font=font(SANS_B, 18), fill=RED)
    y += 26
    also = [
        "North Korea signals further nuclear expansion.",
        "UK migration falls to its lowest level since 2012.",
        "India marks 77th Constitution Day amid protests.",
    ]
    af = font(SANS, 19)
    leading = 26
    while also and y + len(also) * leading > H - 50:
        if leading > 22:
            leading -= 1
        else:
            also.pop()
    for item in also:
        d.ellipse([M, y + 7, M + 7, y + 14], fill=RED)
        d.text((M + 16, y), item, font=af, fill=INK)
        y += leading

    # --- footer ---------------------------------------------------------
    rule(d, H - 44, 1)
    foot = font(SANS, 15)
    d.text(
        (W / 2, H - 34),
        "The World  ·  All stories first reported on Thursday, 26 November 2026  ·  "
        "Sources: Reuters, Associated Press, Dow Jones",
        font=foot, fill=GRAY, anchor="ma",
    )

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
