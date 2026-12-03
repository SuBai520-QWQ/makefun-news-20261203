"""Draw a one-page, illustrated front page for 3 December 2026.

The shipped Node entrypoint copies the finished image in the offline grader.
Run this file locally with Pillow to regenerate entry.png.
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import math
import os

W = H = 1024
PAPER = (245, 241, 231)
INK = (25, 39, 54)
MUTED = (92, 102, 108)
RED = (178, 58, 43)
TEAL = (26, 112, 117)
GOLD = (224, 166, 74)
OUT = Path(__file__).with_name("entry.png")
FONT_DIR = Path(os.environ.get("NEWSIMAGE_FONT_DIR", "/usr/share/fonts/truetype/dejavu"))
SANS = str(FONT_DIR / "DejaVuSans.ttf")
SANS_BOLD = str(FONT_DIR / "DejaVuSans-Bold.ttf")
SERIF_BOLD = str(FONT_DIR / "DejaVuSerif-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def text_width(draw, text, fnt):
    return draw.textlength(text, font=fnt)


def wrap(draw, text, fnt, width):
    lines, line = [], ""
    for word in text.split():
        candidate = (line + " " + word).strip()
        if line and text_width(draw, candidate, fnt) > width:
            lines.append(line)
            line = word
        else:
            line = candidate
    if line:
        lines.append(line)
    if any(text_width(draw, line, fnt) > width for line in lines):
        raise ValueError(f"Text exceeds its column: {text}")
    return lines


def paragraph(draw, xy, text, fnt, fill, width, leading, bottom=None):
    x, y = xy
    for line in wrap(draw, text, fnt, width):
        if bottom is not None and draw.textbbox((x, y), line, font=fnt)[3] > bottom:
            raise ValueError(f"Text exceeds its panel: {text}")
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def city_art():
    w, h = 440, 274
    art = Image.new("RGB", (w, h))
    px = art.load()
    for y in range(h):
        t = y / h
        row = (int(25 + 24*t), int(46 + 29*t), int(67 + 29*t))
        for x in range(w):
            px[x, y] = row
    d = ImageDraw.Draw(art)

    # A deliberately schematic city and shopping centre. This is original
    # editorial artwork, not a reconstruction or a photograph of the scene.
    d.polygon([(0, 190), (58, 171), (105, 191), (163, 158), (214, 187),
               (268, 166), (325, 189), (375, 169), (440, 187), (440, h), (0, h)],
              fill=(26, 49, 65))
    buildings = [(12, 137, 75, 223), (85, 159, 140, 226),
                 (339, 134, 393, 225), (404, 162, 440, 228)]
    for bx0, by0, bx1, by1 in buildings:
        d.rectangle((bx0, by0, bx1, by1), fill=(37, 59, 71))
        d.line((bx0, by0, bx1, by0), fill=(94, 113, 114), width=2)
        for wx in range(bx0 + 10, bx1 - 5, 15):
            for wy in range(by0 + 12, by1 - 7, 17):
                if (wx + wy) % 3:
                    d.rectangle((wx, wy, wx+4, wy+6), fill=(216, 169, 96))
    # A smoke plume rises behind the broken roof of a low retail building.
    smoke = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    sd = ImageDraw.Draw(smoke)
    for x, y, r, a in [(253, 164, 27, 110), (272, 140, 30, 100),
                        (292, 115, 26, 90), (315, 94, 22, 65), (334, 77, 17, 45)]:
        sd.ellipse((x-r, y-r, x+r, y+r), fill=(165, 155, 143, a))
    art = Image.alpha_composite(art.convert("RGBA"), smoke).convert("RGB")
    d = ImageDraw.Draw(art)
    d.rectangle((143, 190, 333, 239), fill=(61, 84, 91))
    d.polygon([(143, 190), (143, 178), (232, 178), (245, 191),
               (259, 173), (275, 183), (333, 178), (333, 190)], fill=(120, 141, 143))
    d.polygon([(232, 178), (245, 191), (259, 173), (253, 196)], fill=(12, 29, 43))
    for wx in range(155, 326, 24):
        d.rectangle((wx, 202, wx+13, 226), fill=(214, 164, 92))
        d.line((wx+6, 202, wx+6, 226), fill=(61, 84, 91), width=2)
    d.rectangle((212, 203, 240, 239), fill=(16, 40, 54))
    d.line((0, 241, w, 241), fill=(20, 38, 52), width=6)
    # A tiny fixed-wing drone silhouette gives the lead a recognisable subject.
    d.polygon([(84, 81), (112, 91), (146, 82), (121, 99),
               (129, 109), (111, 103), (96, 107), (102, 97)], fill=(214, 220, 212))
    d.rectangle((0, 0, w, 39), fill=(13, 30, 47))
    d.text((18, 9), "KYIV  /  UKRAINE", font=font(SANS_BOLD, 17), fill=(245, 241, 231))
    d.text((w - 114, 11), "03 DEC 2026", font=font(SANS, 13), fill=(218, 192, 148))
    d.text((18, 253), "OBOLON  /  EDITORIAL ILLUSTRATION", font=font(SANS_BOLD, 11),
           fill=(232, 225, 207))
    return art


def draw_icon(draw, x, y, kind):
    c = TEAL
    if kind == "rail":
        draw.line((x+2, y+33, x+38, y+33), fill=c, width=3)
        draw.rounded_rectangle((x+7, y+5, x+33, y+27), radius=6, outline=c, width=3)
        draw.line((x+12, y+12, x+28, y+12), fill=c, width=2)
        draw.ellipse((x+12, y+28, x+17, y+33), fill=c)
        draw.ellipse((x+25, y+28, x+30, y+33), fill=c)
    elif kind == "wave":
        draw.polygon([(x+4, y+16), (x+37, y+16), (x+31, y+25), (x+11, y+25)], outline=c, width=2)
        draw.line((x+20, y+6, x+20, y+16), fill=c, width=2)
        draw.line((x+14, y+8, x+27, y+8), fill=c, width=2)
        draw.arc((x+1, y+23, x+20, y+36), 0, 180, fill=c, width=2)
        draw.arc((x+20, y+23, x+39, y+36), 0, 180, fill=c, width=2)
    elif kind == "sun":
        draw.ellipse((x+12, y+12, x+30, y+30), outline=c, width=3)
        for a in range(0, 360, 45):
            cx, cy = x+21, y+21
            r1, r2 = 14, 20
            p1 = (cx + math.cos(math.radians(a))*r1, cy + math.sin(math.radians(a))*r1)
            p2 = (cx + math.cos(math.radians(a))*r2, cy + math.sin(math.radians(a))*r2)
            draw.line((p1, p2), fill=c, width=2)
    else:
        draw.arc((x+11, y+2, x+31, y+27), 180, 360, fill=c, width=3)
        draw.rounded_rectangle((x+6, y+15, x+36, y+37), radius=3, outline=c, width=3)
        draw.ellipse((x+18, y+22, x+24, y+28), fill=c)
        draw.line((x+21, y+26, x+21, y+32), fill=c, width=2)


def story_card(draw, x, y, w, h, number, section, headline, detail, icon):
    draw.rectangle((x, y, x+w, y+h), outline=(187, 188, 177), width=1)
    draw.rectangle((x, y+1, x+4, y+h-1), fill=TEAL)
    draw.text((x+20, y+14), f"{number}  /  {section}", font=font(SANS_BOLD, 14), fill=RED)
    draw_icon(draw, x+17, y+55, icon)
    tx = x + 70
    maxw = w - 90
    fhead = font(SERIF_BOLD, 30)
    yy = y + 41
    lines = wrap(draw, headline, fhead, maxw)
    if len(lines) > 2:
        raise ValueError(f"Headline needs more than two lines: {headline}")
    for line in lines:
        draw.text((tx, yy), line, font=fhead, fill=INK)
        yy += 34
    paragraph(draw, (tx, y+112), detail, font(SANS, 16), MUTED, maxw, 20, bottom=y+h-12)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead and unmistakable date.
    d.line((48, 37, 976, 37), fill=INK, width=3)
    d.text((49, 48), "THE WORLD", font=font(SERIF_BOLD, 34), fill=INK)
    d.text((50, 87), "IN FOCUS  /  A ONE-DAY FRONT PAGE", font=font(SANS_BOLD, 13), fill=TEAL)
    d.rounded_rectangle((785, 53, 975, 95), radius=3, fill=INK)
    d.text((804, 65), "GLOBAL  ·  337/365", font=font(SANS_BOLD, 14), fill=PAPER)
    d.line((48, 112, 976, 112), fill=RED, width=2)
    d.text((48, 126), "THURSDAY, 3 DECEMBER 2026", font=font(SERIF_BOLD, 40), fill=INK)
    d.text((49, 176), "WAR  /  DIPLOMACY  /  MIGRATION  /  CLIMATE  /  TECHNOLOGY  /  JUSTICE", font=font(SANS, 15), fill=MUTED)

    # Lead: today's shopping-centre attack, with the updated toll. The previous
    # day's Ukraine-wide death toll is deliberately not treated as today's.
    art = city_art()
    img.paste(art, (48, 211))
    d.rectangle((48, 211, 488, 485), outline=INK, width=2)
    tx, ty, tw = 526, 217, 450
    d.text((tx, ty), "THE LEAD  /  UKRAINE", font=font(SANS_BOLD, 16), fill=RED)
    d.line((tx, ty+28, tx+tw, ty+28), fill=(190, 189, 177), width=1)
    headline = "RUSSIAN STRIKE HITS KYIV MALL"
    fhead = font(SERIF_BOLD, 40)
    yy = ty + 42
    for line in wrap(d, headline, fhead, tw):
        d.text((tx, yy), line, font=fhead, fill=INK)
        yy += 46
    d.text((tx, 360), "AT LEAST", font=font(SANS_BOLD, 12), fill=RED)
    d.text((tx-3, 371), "5", font=font(SERIF_BOLD, 72), fill=RED)
    d.text((tx+68, 382), "DEAD", font=font(SANS_BOLD, 26), fill=INK)
    d.text((tx+68, 419), "31 injured across Kyiv, mayor says.", font=font(SANS, 18), fill=INK)
    d.text((tx, 462), "BBC NEWS  /  UPDATED 3 DEC, 15:10 UTC", font=font(SANS, 12), fill=MUTED)

    d.line((48, 505, 976, 505), fill=INK, width=2)
    d.text((48, 516), "BEYOND THE LEAD", font=font(SANS_BOLD, 15), fill=INK)
    d.text((772, 518), "FOUR STORIES  /  FOUR BEATS", font=font(SANS, 12), fill=MUTED)

    cards = [
        ("BEIJING / DIPLOMACY", "KIM ENDS CHINA STATE VISIT",
         "Beijing confirms visit has ended after Kim's talks with Xi.", "rail"),
        ("WEST AFRICA / MIGRATION", "BOAT DISASTER OFF MAURITANIA",
         "Bargny mourns; local officials fear 224 dead. Toll unconfirmed.", "wave"),
        ("WORLD / CLIMATE", "RECORD EL NIÑO DRIVES NEW HEAT",
         "UN weather agency: strongest on record; expected to last into 2027.", "sun"),
        ("WORLD / TECHNOLOGY", "TECH FIRMS URGE SECURITY UPDATE",
         "Eight companies call for stronger encryption as AI risks grow.", "lock"),
    ]
    positions = [(48, 544), (520, 544), (48, 722), (520, 722)]
    for i, ((section, title, detail, icon), (x, y)) in enumerate(zip(cards, positions), 1):
        story_card(d, x, y, 456, 164, f"0{i}", section, title, detail, icon)

    d.line((48, 904, 976, 904), fill=RED, width=2)
    d.line((503, 921, 503, 983), fill=(187, 188, 177), width=1)
    d.text((49, 919), "NEPAL  /  FLOOD AFTERMATH", font=font(SANS_BOLD, 13), fill=RED)
    d.text((49, 940), "3,915 missing declared dead", font=font(SERIF_BOLD, 24), fill=INK)
    d.text((49, 973), "August disaster; total toll rises to 5,366.", font=font(SANS, 15), fill=MUTED)
    d.text((520, 919), "BOLIVIA  /  JUSTICE", font=font(SANS_BOLD, 13), fill=RED)
    d.text((520, 940), "Ex-army chief gets 15 years", font=font(SERIF_BOLD, 24), fill=INK)
    d.text((520, 973), "Zúñiga convicted over the 2024 uprising.", font=font(SANS, 15), fill=MUTED)
    d.text((49, 1002), "Original illustration  ·  Reporting: BBC / Yonhap  ·  Source links in SOURCES.md", font=font(SANS, 11), fill=MUTED)
    d.text((863, 1002), "7 STORIES / 1 DAY", font=font(SANS_BOLD, 11), fill=INK)

    img.save(OUT, format="PNG", optimize=True)
    print(f"saved {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
