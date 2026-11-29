"""Build-time renderer for the 29 November 2026 world-news image.

Draws entry.png (1024x1024, one newspaper-style front page) with Pillow.
This script runs ONLY at build time on this machine. The entry program
itself (main.py) is stdlib-only and just copies the finished entry.png to
the output directory, because the grader's python:3.13 image has no Pillow.
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

# Newsprint palette: warm paper, dark navy ink, one red accent.
PAPER = (247, 243, 234)
INK = (18, 28, 48)
NAVY = (16, 32, 66)
RED = (178, 34, 34)
TEAL = (14, 94, 90)
GOLD = (176, 124, 22)
GREY = (90, 96, 110)
LINE = (200, 192, 176)
PANEL = (255, 252, 246)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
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


def draw_wrapped(draw, x, y, text, fnt, fill, max_w, leading=6):
    lines = wrap(draw, text, fnt, max_w)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + leading
    return y


def kicker(draw, x, y, text, color=RED):
    f = font(SANS_B, 21)
    draw.text((x, y), text.upper(), font=f, fill=color)
    return y + 30

def icon_ballot(d, x, y, s, c1=NAVY, c2=RED):
    """Ballot box with a slip going in."""
    d.rectangle([x, y + s * 0.45, x + s, y + s], fill=c1)
    d.rectangle([x - s * 0.06, y + s * 0.32, x + s * 1.06, y + s * 0.48], fill=c1)
    d.rectangle([x + s * 0.36, y + s * 0.38, x + s * 0.64, y + s * 0.44], fill=PAPER)
    d.polygon([(x + s * 0.30, y + s * 0.30), (x + s * 0.62, y - s * 0.12),
               (x + s * 0.78, y + s * 0.02), (x + s * 0.46, y + s * 0.42)],
              fill=(255, 255, 255), outline=c2, width=3)
    d.line([(x + s * 0.34, y + s * 0.08), (x + s * 0.46, y + s * 0.20),
            (x + s * 0.62, y - s * 0.04)], fill=c2, width=5)


def icon_ship(d, x, y, s, c1=NAVY, c2=RED):
    """Tanker on waves, with a small burst above it."""
    d.polygon([(x, y + s * 0.55), (x + s, y + s * 0.55),
               (x + s * 0.88, y + s * 0.95), (x + s * 0.12, y + s * 0.95)],
              fill=c1)
    d.rectangle([x + s * 0.30, y + s * 0.18, x + s * 0.44, y + s * 0.55], fill=c1)
    d.rectangle([x + s * 0.52, y + s * 0.30, x + s * 0.62, y + s * 0.55], fill=c1)
    d.line([(x + s * 0.37, y + s * 0.18), (x + s * 0.37, y)], fill=c1, width=4)
    for i, wy in enumerate((0.98, 1.06)):
        yy = y + s * wy
        d.arc([x, yy, x + s * 0.5, yy + s * 0.22], 0, 180, fill=TEAL, width=5)
        d.arc([x + s * 0.5, yy, x + s, yy + s * 0.22], 0, 180, fill=TEAL, width=5)
    cx, cy = x + s * 0.78, y + s * 0.10
    for ang in range(0, 360, 45):
        import math
        r1, r2 = s * 0.10, s * 0.20
        a = math.radians(ang)
        d.line([(cx + r1 * math.cos(a), cy + r1 * math.sin(a)),
                (cx + r2 * math.cos(a), cy + r2 * math.sin(a))],
               fill=c2, width=4)


def icon_school(d, x, y, s, c1=TEAL, c2=RED):
    """Schoolhouse with a warning triangle."""
    d.polygon([(x, y + s * 0.42), (x + s * 0.5, y), (x + s, y + s * 0.42)],
              fill=c1)
    d.rectangle([x + s * 0.10, y + s * 0.42, x + s * 0.90, y + s * 0.95], fill=c1)
    d.rectangle([x + s * 0.42, y + s * 0.62, x + s * 0.58, y + s * 0.95],
                fill=PAPER)
    d.rectangle([x + s * 0.18, y + s * 0.55, x + s * 0.32, y + s * 0.72],
                fill=PAPER)
    d.rectangle([x + s * 0.68, y + s * 0.55, x + s * 0.82, y + s * 0.72],
                fill=PAPER)
    d.polygon([(x + s * 0.78, y + s * 0.42), (x + s * 1.02, y + s * 0.42),
               (x + s * 0.90, y + s * 0.14)], fill=c2)
    d.text((x + s * 0.86, y + s * 0.20), "!", font=font(SANS_B, int(s * 0.22)),
           fill=(255, 255, 255))


def icon_tennis(d, x, y, s, c1=(196, 168, 30), c2=(255, 255, 255)):
    """Tennis ball with curved seams."""
    d.ellipse([x, y, x + s, y + s], fill=c1, outline=INK, width=3)
    d.arc([x - s * 0.28, y + s * 0.08, x + s * 0.42, y + s * 0.92],
          -70, 70, fill=c2, width=5)
    d.arc([x + s * 0.58, y + s * 0.08, x + s * 1.28, y + s * 0.92],
          110, 250, fill=c2, width=5)


def icon_quake(d, x, y, s, c1=RED):
    """Seismograph zigzag over a cracked ground line."""
    pts = [(x, y + s * 0.55), (x + s * 0.18, y + s * 0.55),
           (x + s * 0.28, y + s * 0.18), (x + s * 0.38, y + s * 0.88),
           (x + s * 0.50, y + s * 0.30), (x + s * 0.60, y + s * 0.62),
           (x + s * 0.70, y + s * 0.42), (x + s * 0.82, y + s * 0.55),
           (x + s, y + s * 0.55)]
    d.line(pts, fill=c1, width=5, joint="curve")
    d.line([(x, y + s * 0.95), (x + s, y + s * 0.95)], fill=INK, width=4)


def icon_dove(d, x, y, s, c1=(120, 130, 150)):
    """Simple dove silhouette (peace) with an olive sprig."""
    d.ellipse([x + s * 0.10, y + s * 0.42, x + s * 0.62, y + s * 0.78],
              fill=c1)
    d.ellipse([x + s * 0.48, y + s * 0.28, x + s * 0.74, y + s * 0.54],
              fill=c1)
    d.polygon([(x + s * 0.68, y + s * 0.32), (x + s * 0.98, y + s * 0.22),
               (x + s * 0.72, y + s * 0.48)], fill=c1)
    d.polygon([(x + s * 0.18, y + s * 0.48), (x - s * 0.06, y + s * 0.86),
               (x + s * 0.30, y + s * 0.72)], fill=c1)
    d.ellipse([x + s * 0.62, y + s * 0.34, x + s * 0.67, y + s * 0.39],
              fill=INK)
    d.line([(x + s * 0.72, y + s * 0.44), (x + s * 0.94, y + s * 0.62)],
           fill=TEAL, width=4)
    d.ellipse([x + s * 0.88, y + s * 0.56, x + s * 0.98, y + s * 0.66],
              fill=TEAL)


def header(d):
    d.rectangle([0, 0, W, 132], fill=NAVY)
    d.rectangle([0, 132, W, 138], fill=RED)
    d.text((32, 18), "SUNDAY, 29 NOVEMBER 2026",
           font=font(SERIF_B, 54), fill=(255, 255, 255))
    d.text((32, 88), "THE WORLD IN ONE DAY  ·  WORLD NEWS IN A SINGLE IMAGE",
           font=font(SANS_B, 22), fill=(196, 205, 224))


def lead(d):
    """Spain votes today: the day's biggest story, full-width lead."""
    x0, y0, x1, y1 = 28, 154, W - 28, 380
    d.rectangle([x0, y0, x1, y1], fill=PANEL, outline=LINE, width=2)
    d.rectangle([x0, y0, x1, y0 + 6], fill=RED)
    tx = x0 + 24
    ty = y0 + 20
    ty = kicker(d, tx, ty, "Europe  ·  Lead story")
    d.text((tx, ty), "SPAIN VOTES TODAY",
           font=font(SERIF_B, 54), fill=INK)
    ty += 68
    ty = draw_wrapped(
        d, tx, ty,
        "Snap general election: 38.7m voters choose\n"
        "all 350 Congress seats — 176 for a majority.",
        font(SANS, 25), INK, 580, leading=8)
    d.text((tx, y1 - 42), "Polls 09:00–20:00 CET  ·  Polls tip the People's Party",
           font=font(SANS_B, 22), fill=GREY)
    icon_ballot(d, x1 - 200, y0 + 66, 140)


def panel(d, x0, y0, x1, y1, region, headline, body, icon, accent=RED):
    d.rectangle([x0, y0, x1, y1], fill=PANEL, outline=LINE, width=2)
    d.rectangle([x0, y0, x1, y0 + 5], fill=accent)
    pad = 20
    tx = x0 + pad
    ty = y0 + 14
    d.text((tx, ty), region.upper(), font=font(SANS_B, 19), fill=accent)
    ty += 30
    d.text((tx, ty), headline, font=font(SERIF_B, 28), fill=INK)
    ty += 42
    icon(d, x1 - 88, ty + 6, 68)
    draw_wrapped(d, tx, ty, body, font(SANS, 21), (48, 52, 66),
                 x1 - x0 - 2 * pad - 92, leading=6)


def footer(d):
    y = 972
    d.line([(28, y), (W - 28, y)], fill=LINE, width=2)
    d.text((28, y + 12),
           "Also in the news:  Netanyahu offers rival Eisenkot first turn as PM  ·  "
           "Chess title level at 2–2  ·  New Zealand vote ends in deadlock",
           font=font(SANS, 19), fill=GREY)
    d.text((28, y + 38), "Events reported on 29 November 2026  ·  make.fun news-image-20261129",
           font=font(SANS, 17), fill=GREY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    header(d)
    lead(d)
    gx, gy = 28, 432
    cw, ch, gap = 304, 252, 16
    stories = [
        ("Asia · Taiwan", "KMT WINS TAIWAN\nLOCAL POLLS",
         "Opposition takes 11 of 22 mayor and county posts; "
         "nuclear restart referendum passes.",
         icon_ballot, NAVY),
        ("Asia · Afghanistan", "SCHOOL BLAST\nIN KUNAR",
         "Explosion at a mining depot beside a school in Asadabad: "
         "10 killed, 110 hurt — mostly children.",
         icon_school, TEAL),
        ("Middle East", "TANKERS HIT MINES\nNEAR HORMUZ",
         "Two tankers explode and catch fire after striking mines "
         "near Khasab; Iran says it downed a drone.",
         icon_ship, NAVY),
        ("Asia · Myanmar", "AIRSTRIKES KILL\nABOUT 60",
         "Three days of strikes, witnesses say — 21 dead at a "
         "wedding venue in Moe Bye, five of them children.",
         icon_dove, GOLD),
        ("Sport · Davis Cup", "SPAIN INTO THE\nDAVIS CUP FINAL",
         "Alcaraz powers Spain past Great Britain 2–0 in Bologna; "
         "the final awaits on Sunday.",
         icon_tennis, TEAL),
        ("Americas · USA", "MAGNITUDE 5.0\nQUAKE OFF L.A.",
         "Tremors shake Los Angeles from a quake off Manhattan Beach; "
         "no major damage reported.",
         icon_quake, RED),
    ]
    for i, (region, head, body, icon, accent) in enumerate(stories):
        col, row = i % 3, i // 3
        x0 = gx + col * (cw + gap)
        y0 = gy + row * (ch + gap)
        panel(d, x0, y0, x0 + cw, y0 + ch, region, head, body, icon, accent)
    footer(d)
    img.save(OUT, optimize=True)
    print("wrote", OUT, img.size)


if __name__ == "__main__":
    main()
