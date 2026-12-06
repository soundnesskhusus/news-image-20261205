#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news front page (1024x1024).

In-session drawing only: the graded entrypoint main.py never imports
this file, it only copies the finished entry.png.
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (24, 24, 22)
SOFT_INK = (74, 70, 64)
RULE = (24, 24, 22)
RED = (163, 22, 33)
NAVY = (18, 33, 61)
NAVY_LIGHT = (34, 56, 92)
GOLD = (198, 148, 44)
PANEL = (255, 252, 245)
PANEL_EDGE = (196, 188, 168)
STAR = (235, 228, 200)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap measured with the real font."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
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


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def headline_block(draw, x, y, w, kick, head, body, head_size=30,
                   body_size=19, head_font=None, body_font=None):
    """A kicker line, a wrapped headline, then a wrapped one-line body."""
    hf = head_font or font("DejaVuSans-Bold.ttf", head_size)
    bf = body_font or font("DejaVuSans.ttf", body_size)
    if kick:
        kf = font("DejaVuSans-Bold.ttf", 15)
        draw.text((x, y), kick, font=kf, fill=RED)
        y += 22
    lines = wrap(draw, head, hf, w)
    y = draw_lines(draw, lines, x, y, hf, INK, head_size + 6)
    y += 4
    blines = wrap(draw, body, bf, w)
    y = draw_lines(draw, blines, x, y, bf, SOFT_INK, body_size + 6)
    return y


def hrule(draw, x0, x1, y, width=2, fill=RULE):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def starfield(draw, box, count=90, seed=7):
    """Deterministic scatter of tiny stars inside a dark rectangle."""
    import random
    rng = random.Random(seed)
    x0, y0, x1, y1 = box
    for _ in range(count):
        sx = rng.randint(x0 + 4, x1 - 4)
        sy = rng.randint(y0 + 4, y1 - 4)
        r = rng.choice([1, 1, 1, 2])
        shade = rng.choice([(255, 255, 255), (220, 220, 200), (200, 210, 235)])
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=shade)


def draw_asteroid_scene(draw, box):
    """A small dark space scene: stars, a cratered asteroid, a probe."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=NAVY)
    starfield(draw, box, count=70, seed=11)
    cx, cy = x0 + (x1 - x0) * 3 // 4, y0 + (y1 - y0) // 2 + 8
    rx, ry = 92, 72
    draw.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(148, 140, 126))
    draw.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], outline=(90, 84, 72), width=3)
    for ox, oy, cr in [(-46, -22, 16), (22, 26, 20), (40, -32, 11),
                       (-10, 34, 10), (54, 6, 8), (-60, 14, 7)]:
        draw.ellipse([cx + ox - cr, cy + oy - cr, cx + ox + cr, cy + oy + cr],
                     fill=(120, 113, 100))
    # probe: a small gold body with solar panels, on a dotted path
    px, py = x0 + 52, y0 + 44
    for i in range(5):
        t = i / 4
        dx = int(px + (cx - rx - 30 - px) * t)
        dy = int(py + (cy - 30 - py) * t)
        draw.ellipse([dx - 2, dy - 2, dx + 2, dy + 2], fill=GOLD)
    draw.line([(px, py), (cx - rx - 28, cy - 30)], fill=GOLD, width=2)
    draw.rectangle([px - 14, py - 6, px + 14, py + 6], fill=GOLD,
                   outline=(120, 88, 20), width=2)
    draw.rectangle([px - 34, py - 3, px - 14, py + 3], fill=(60, 90, 140))
    draw.rectangle([px + 14, py - 3, px + 34, py + 3], fill=(60, 90, 140))
    draw.text((x0 + 14, y1 - 30), "TIANWEN-2  •  2016 HO3",
              font=font("DejaVuSans-Bold.ttf", 15), fill=(220, 220, 210))


def masthead(draw):
    title = font("DejaVuSerif-Bold.ttf", 78)
    draw.text((512, 26), "THE WORLD TODAY", font=title, fill=INK, anchor="ma")
    sub = font("DejaVuSans-Bold.ttf", 20)
    draw.text((512, 116), "SATURDAY  •  5 DECEMBER 2026  •  SIX STORIES THAT SHAPED THE DAY",
              font=sub, fill=RED, anchor="ma")
    hrule(draw, 36, 988, 146, width=4)
    hrule(draw, 36, 988, 152, width=1)


def lead_panel(draw):
    x0, y0, x1, y1 = 36, 168, 988, 452
    draw.rectangle([x0, y0, x1, y1], fill=PANEL, outline=PANEL_EDGE, width=2)
    # illustration on the right
    ix0, iy0, ix1, iy1 = 636, y0 + 16, x1 - 16, y1 - 16
    draw_asteroid_scene(draw, (ix0, iy0, ix1, iy1))
    tx = x0 + 22
    ty = y0 + 18
    draw.text((tx, ty), "LEAD  •  SPACE", font=font("DejaVuSans-Bold.ttf", 16),
              fill=RED)
    ty += 28
    head = font("DejaVuSans-Bold.ttf", 34)
    lines = wrap(draw, "China samples an asteroid for the first time",
                 head, 560)
    ty = draw_lines(draw, lines, tx, ty, head, INK, 41)
    ty += 8
    body = font("DejaVuSans.ttf", 19)
    blines = wrap(
        draw,
        "Tianwen-2 touched asteroid 2016 HO3 (Kamo'oalewa) at 11:59 "
        "Beijing time and lifted off with its first samples. China is "
        "the third country to sample an asteroid; the samples are due "
        "back on Earth late in 2027.",
        body, 560)
    draw_lines(draw, blines, tx, ty, body, SOFT_INK, 25)


def panel(draw, x0, y0, x1, y1, kick, head, body, head_size=27):
    draw.rectangle([x0, y0, x1, y1], fill=PANEL, outline=PANEL_EDGE, width=2)
    draw.rectangle([x0, y0, x1, y0 + 6], fill=RED)
    inner_x = x0 + 18
    inner_w = x1 - x0 - 36
    headline_block(draw, inner_x, y0 + 20, inner_w, kick, head, body,
                   head_size=head_size, body_size=18)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    masthead(draw)
    lead_panel(draw)

    # middle row: two wide panels
    panel(draw, 36, 468, 502, 700, "MIDDLE EAST",
          "Saudi coalition vows \u2018decisive\u2019 response",
          "The Houthis threaten Al Faisaliah Tower and Aramco HQ in "
          "Riyadh if the coalition hits the Sanaa fuel depot.")
    panel(draw, 522, 468, 988, 700, "UNITED STATES",
          "Fort Hood gunman executed by firing squad",
          "Nidal Hasan was pronounced dead at 1:17 p.m. CST \u2014 the "
          "first U.S. military execution in 65 years, and the first by "
          "firing squad since World War II.")

    # bottom row: three panels
    panel(draw, 36, 716, 348, 972, "SECURITY",
          "MI6 chief: AI needs hotlines with China",
          "\u201cHumans, not algorithms, must remain in control,\u201d "
          "Blaise Metreweli tells the Doha Forum.",
          head_size=25)
    panel(draw, 356, 716, 668, 972, "STRAIT OF HORMUZ",
          "Iran claims seizure of U.S. drone boat",
          "The Revolutionary Guard says it took a Corsair unmanned "
          "vessel overnight. The U.S. has not confirmed it.",
          head_size=25)
    panel(draw, 676, 716, 988, 972, "WASHINGTON",
          "Senate Democrats press Iran war funding limits",
          "With funding set to lapse on Dec. 11, Democrats seek to bar "
          "money for offensive operations, including the port blockade.",
          head_size=25)

    hrule(draw, 36, 988, 988, width=2)
    foot = font("DejaVuSans.ttf", 15)
    draw.text((512, 996),
              "Sources: CNSA  •  Reuters  •  AP  •  SPA  •  Iranian state media  •  All events first reported 5 December 2026",
              font=foot, fill=SOFT_INK, anchor="ma")
    return img


if __name__ == "__main__":
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    build().save(out, "PNG")
    print("wrote", out)
