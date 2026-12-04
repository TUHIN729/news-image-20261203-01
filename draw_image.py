#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news front page (1024x1024 PNG).

Own authored code: PIL shapes + text only, no external assets.
Facts are the six verified stories of Thursday 3 December 2026 plus a
three-item footer strip, as supplied in the build brief.
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


F_TITLE = font(SERIF_B, 66)
F_DATE = font(SANS_B, 42)
F_HEAD = font(SANS_B, 30)
F_HEAD_SMALL = font(SANS_B, 27)
F_HEAD_XS = font(SANS_B, 25)
F_HEAD_XXS = font(SANS_B, 23)
F_CAP = font(SANS, 21)
F_FOOT_HEAD = font(SANS_B, 21)
F_FOOT = font(SANS, 19)


def fit_headline(draw, text, max_w):
    """Largest headline font (30/27/25) that fits max_w."""
    for fnt in (F_HEAD, F_HEAD_SMALL, F_HEAD_XS, F_HEAD_XXS):
        if draw.textlength(text, font=fnt) <= max_w:
            return fnt
    return F_HEAD_XS

INK = (20, 20, 20)
PAPER = (255, 253, 247)
RED = (178, 34, 34)
DARKRED = (120, 20, 20)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to pixel width."""
    lines = []
    for para in text.split("\n"):
        line = ""
        for word in para.split(" "):
            trial = (line + " " + word).strip()
            if draw.textlength(trial, font=fnt) <= width:
                line = trial
            else:
                if line:
                    lines.append(line)
                line = word
        if line:
            lines.append(line)
    return lines


def draw_text_block(draw, x, y, text, fnt, color, width, leading=28):
    lines = wrap(draw, text, fnt, width)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y


def panel(draw, x, y, w, h, bg, accent):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=10,
                           fill=bg, outline=accent, width=4)
    draw.rectangle([x, y, x + w, y + 8], fill=accent)


def pict_tanker(draw, x, y, s):
    # Sea
    draw.rectangle([x, y + 78 * s // 100, x + 190 * s // 100, y + 100 * s // 100],
                   fill=(30, 90, 140))
    # Hull
    draw.polygon([(x, y + 55 * s // 100), (x + 150 * s // 100, y + 55 * s // 100),
                  (x + 135 * s // 100, y + 82 * s // 100), (x + 15 * s // 100, y + 82 * s // 100)],
                 fill=(60, 60, 60))
    draw.rectangle([x + 18 * s // 100, y + 30 * s // 100, x + 55 * s // 100, y + 55 * s // 100],
                   fill=(178, 34, 34))
    draw.rectangle([x + 100 * s // 100, y + 38 * s // 100, x + 118 * s // 100, y + 55 * s // 100],
                   fill=(200, 200, 200))
    # Explosion burst
    cx, cy = x + 165 * s // 100, y + 22 * s // 100
    pts = []
    import math
    for i in range(16):
        ang = math.pi * i / 8
        r = (34 if i % 2 == 0 else 16) * s // 100
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    draw.polygon(pts, fill=(255, 170, 0), outline=(220, 60, 0), width=3)
    draw.ellipse([cx - 12 * s // 100, cy - 12 * s // 100,
                  cx + 12 * s // 100, cy + 12 * s // 100], fill=(255, 230, 120))


def pict_kyiv(draw, x, y, s):
    # Shopping centre block
    draw.rectangle([x + 10 * s // 100, y + 40 * s // 100, x + 130 * s // 100, y + 95 * s // 100],
                   fill=(90, 110, 150), outline=(40, 40, 40), width=3)
    for r in range(2):
        for c in range(5):
            draw.rectangle([x + (20 + c * 22) * s // 100, y + (50 + r * 20) * s // 100,
                            x + (36 + c * 22) * s // 100, y + (64 + r * 20) * s // 100],
                           fill=(255, 240, 180))
    draw.rectangle([x + 55 * s // 100, y + 78 * s // 100, x + 85 * s // 100, y + 95 * s // 100],
                   fill=(40, 40, 40))
    # Damage crack + smoke
    draw.line([(x + 70 * s // 100, y + 40 * s // 100), (x + 60 * s // 100, y + 22 * s // 100),
               (x + 80 * s // 100, y + 10 * s // 100)], fill=(60, 60, 60), width=4)
    draw.ellipse([x + 90 * s // 100, y, x + 130 * s // 100, y + 28 * s // 100],
                 fill=(120, 120, 120))
    draw.ellipse([x + 110 * s // 100, y - 6 * s // 100, x + 145 * s // 100, y + 18 * s // 100],
                 fill=(160, 160, 160))


def pict_ballot(draw, x, y, s):
    # Ballot box
    draw.rectangle([x + 25 * s // 100, y + 45 * s // 100, x + 125 * s // 100, y + 95 * s // 100],
                   fill=(40, 90, 160), outline=(20, 40, 80), width=3)
    draw.rectangle([x + 60 * s // 100, y + 32 * s // 100, x + 90 * s // 100, y + 45 * s // 100],
                   fill=(255, 255, 255), outline=(20, 40, 80), width=3)
    # Ballot paper going in
    draw.polygon([(x + 55 * s // 100, y + 5 * s // 100), (x + 95 * s // 100, y + 5 * s // 100),
                  (x + 95 * s // 100, y + 38 * s // 100), (x + 55 * s // 100, y + 38 * s // 100)],
                 fill=(255, 255, 255), outline=(20, 40, 80))
    # Green tick on the paper
    draw.line([(x + 62 * s // 100, y + 22 * s // 100), (x + 72 * s // 100, y + 32 * s // 100),
               (x + 90 * s // 100, y + 10 * s // 100)], fill=(20, 160, 60), width=5)


def pict_bitcoin(draw, x, y, s):
    # Crashing chart
    pts = [(x, y + 15 * s // 100), (x + 35 * s // 100, y + 30 * s // 100),
           (x + 70 * s // 100, y + 22 * s // 100), (x + 105 * s // 100, y + 55 * s // 100),
           (x + 140 * s // 100, y + 85 * s // 100)]
    draw.line(pts, fill=(200, 30, 30), width=6)
    draw.polygon([(x + 140 * s // 100, y + 85 * s // 100), (x + 125 * s // 100, y + 82 * s // 100),
                  (x + 140 * s // 100, y + 68 * s // 100)], fill=(200, 30, 30))
    # Bitcoin coin
    cx, cy, r = x + 55 * s // 100, y + 62 * s // 100, 34 * s // 100
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(247, 147, 26),
                 outline=(160, 90, 0), width=3)
    draw.text((cx, cy), "B", font=font(SANS_B, 44 * s // 100),
              fill=(255, 255, 255), anchor="mm")


def pict_chip(draw, x, y, s):
    # Chip body
    draw.rectangle([x + 35 * s // 100, y + 30 * s // 100, x + 115 * s // 100, y + 80 * s // 100],
                   fill=(30, 60, 40), outline=(10, 30, 15), width=3)
    draw.rectangle([x + 55 * s // 100, y + 45 * s // 100, x + 95 * s // 100, y + 65 * s // 100],
                   fill=(120, 200, 140))
    for i in range(4):
        px = x + (48 + i * 20) * s // 100
        draw.line([(px, y + 18 * s // 100), (px, y + 30 * s // 100)], fill=(80, 80, 80), width=4)
        draw.line([(px, y + 80 * s // 100), (px, y + 92 * s // 100)], fill=(80, 80, 80), width=4)
    # Question / grilling speech lines
    draw.text((x + 118 * s // 100, y + 8 * s // 100), "?", font=font(SANS_B, 34 * s // 100),
              fill=(178, 34, 34))


def pict_mountains(draw, x, y, s):
    draw.polygon([(x, y + 95 * s // 100), (x + 60 * s // 100, y + 10 * s // 100),
                  (x + 120 * s // 100, y + 95 * s // 100)], fill=(70, 90, 120))
    draw.polygon([(x + 45 * s // 100, y + 32 * s // 100), (x + 60 * s // 100, y + 10 * s // 100),
                  (x + 75 * s // 100, y + 32 * s // 100)], fill=(255, 255, 255))
    draw.polygon([(x + 70 * s // 100, y + 95 * s // 100), (x + 125 * s // 100, y + 30 * s // 100),
                  (x + 175 * s // 100, y + 95 * s // 100)], fill=(100, 120, 150))
    draw.polygon([(x + 113 * s // 100, y + 48 * s // 100), (x + 125 * s // 100, y + 30 * s // 100),
                  (x + 137 * s // 100, y + 48 * s // 100)], fill=(255, 255, 255))
    draw.rectangle([x, y + 95 * s // 100, x + 190 * s // 100, y + 100 * s // 100],
                   fill=(60, 100, 60))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 24  # margin

    # ---- Masthead ----
    d.text((W // 2, 52), "THE WORLD IN ONE DAY", font=F_TITLE, fill=INK, anchor="mm")
    d.text((W // 2, 116), "THURSDAY 3 DECEMBER 2026", font=F_DATE, fill=RED, anchor="mm")
    d.line([(M, 148), (W - M, 148)], fill=INK, width=4)
    d.line([(M, 154), (W - M, 154)], fill=INK, width=2)

    # ---- Lead panel: Strait of Hormuz ----
    x, y, w, h = M, 166, W - 2 * M, 206
    panel(d, x, y, w, h, (255, 235, 235), DARKRED)
    d.text((x + 18, y + 16), "TANKER BLAST IN STRAIT OF HORMUZ",
           font=fit_headline(d, "TANKER BLAST IN STRAIT OF HORMUZ", w - 36), fill=DARKRED)
    cap = ("An oil tanker exploded after hitting a sea mine while leaving "
           "the strait. Iran's Revolutionary Guard navy said it was on an "
           "unauthorised southern route under US military aircraft protection.")
    draw_text_block(d, x + 18, y + 58, cap, F_CAP, INK, 660, leading=27)
    pict_tanker(d, x + 730, y + 92, 100)

    # ---- Grid: 2 x 2 ----
    gw, gh, gap = (W - 2 * M - 16) // 2, 200, 14
    gy0 = 384

    # Kyiv
    x, y = M, gy0
    panel(d, x, y, gw, gh, (235, 240, 250), (30, 60, 120))
    d.text((x + 16, y + 14), "KYIV MALL HIT",
           font=fit_headline(d, "KYIV MALL HIT", gw - 32), fill=(30, 60, 120))
    draw_text_block(d, x + 16, y + 54,
                    "Russian strike on a shopping centre in Obolon kills at "
                    "least 4; 24 killed across Ukraine. Berlin summons the ambassador.",
                    F_CAP, INK, 300, leading=27)
    pict_kyiv(d, x + 320, y + 96, 90)

    # Israel
    x = M + gw + gap
    panel(d, x, y, gw, gh, (235, 245, 235), (20, 110, 60))
    d.text((x + 16, y + 14), "EISENKOT BACK ON TRACK",
           font=fit_headline(d, "EISENKOT BACK ON TRACK", gw - 32), fill=(20, 110, 60))
    draw_text_block(d, x + 16, y + 54,
                    "Israel's PM-elect moves to unseat Netanyahu as allied "
                    "lawmakers break with his refusal of Arab-backed coalition.",
                    F_CAP, INK, 300, leading=27)
    pict_ballot(d, x + 320, y + 96, 90)

    # Bitcoin
    x, y = M, gy0 + gh + gap
    panel(d, x, y, gw, gh, (255, 242, 220), (180, 90, 0))
    d.text((x + 16, y + 14), "BITCOIN CRASHES BELOW $55,000",
           font=fit_headline(d, "BITCOIN CRASHES BELOW $55,000", gw - 32), fill=(180, 90, 0))
    draw_text_block(d, x + 16, y + 54,
                    "Bitcoin loses more than 14% in a day, its lowest since "
                    "September 2024.",
                    F_CAP, INK, 300, leading=27)
    pict_bitcoin(d, x + 320, y + 96, 90)

    # Nvidia
    x = M + gw + gap
    panel(d, x, y, gw, gh, (235, 240, 235), (30, 90, 60))
    d.text((x + 16, y + 14), "NVIDIA GRILLED ON CHINA",
           font=fit_headline(d, "NVIDIA GRILLED ON CHINA", gw - 32), fill=(30, 90, 60))
    draw_text_block(d, x + 16, y + 54,
                    "US senators grill Nvidia chief Jensen Huang over China, "
                    "chip smuggling and export controls.",
                    F_CAP, INK, 300, leading=27)
    pict_chip(d, x + 320, y + 96, 90)

    # ---- Nepal strip ----
    x, y, w, h = M, gy0 + 2 * gh + 2 * gap, W - 2 * M, 104
    panel(d, x, y, w, h, (240, 238, 250), (70, 60, 120))
    d.text((x + 16, y + 12), "NEPAL: NEARLY 4,000 DECLARED DEAD",
           font=fit_headline(d, "NEPAL: NEARLY 4,000 DECLARED DEAD", 740), fill=(70, 60, 120))
    draw_text_block(d, x + 16, y + 50,
                    "3,292 Nepalis and 623 foreigners missing since August's "
                    "floods are now legally declared dead.",
                    F_CAP, INK, 700, leading=25)
    pict_mountains(d, x + 800, y + 4, 80)

    # ---- Footer strip ----
    fy = gy0 + 2 * gh + 2 * gap + 104 + 14
    d.line([(M, fy), (W - M, fy)], fill=INK, width=3)
    items = [
        ("NOBEL:", "Peace Prize chief J\u00f8rgen Watne Frydnes removed from his post."),
        ("CLIMATE:", "El Ni\u00f1o will persist into March 2027, the WMO says."),
        ("BUFFETT:", "Warren Buffett donates over $76 billion in Berkshire shares."),
    ]
    col_w = (W - 2 * M) // 3
    for i, (label, text) in enumerate(items):
        cx = M + i * col_w
        d.text((cx + 4, fy + 12), label, font=F_FOOT_HEAD, fill=RED)
        draw_text_block(d, cx + 4, fy + 42, text, F_FOOT, INK, col_w - 16, leading=23)

    img.save(OUT, "PNG", optimize=True)
    print(f"saved {OUT} {img.size}")


if __name__ == "__main__":
    main()
