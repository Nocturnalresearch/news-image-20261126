"""Draw the front page for Thursday 26 November 2026 as a 1024x1024 PNG.

A newspaper front page for the make.fun news-image-20261126 competition:
masthead, one lead story with a drawn illustration, three more stories in
columns, and a news-in-brief footer. Everything is drawn with Pillow from
the verified stories below; the render is fully deterministic.

Stories (reported 25-26 November 2026):
  1. Houthis claim a strike on Saudi Arabia's Ras Tanura refinery;
     Brent crude settles up 3.5% at $94.61 a barrel.
  2. Trump proposes new Section 301 tariffs on 14 trading partners.
  3. Leaked figures suggest nearly 500,000 Russian deaths in the
     war in Ukraine.
  4. A fuel-tanker crash and fire on Cairo's ring road kills 30.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 232)
INK = (18, 18, 18)
RED = (163, 22, 33)
GREY = (96, 92, 84)
RULE = (40, 40, 40)
SKY_TOP = (44, 62, 92)
SKY_BOT = (214, 138, 74)
FLAME = (232, 122, 32)
DARK = (28, 30, 38)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF = FONT_DIR + "DejaVuSerif.ttf"
SERIF_B = FONT_DIR + "DejaVuSerif-Bold.ttf"
SANS = FONT_DIR + "DejaVuSans.ttf"
SANS_B = FONT_DIR + "DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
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


def para(draw, text, fnt, x, y, max_w, leading):
    lines = wrap(draw, text, fnt, max_w)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=INK)
        y += leading
    return y


def hline(draw, x0, x1, y, width=2, fill=RULE):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def refinery_image(w, h):
    """Dusk skyline of an oil refinery, drawn at a fixed height then scaled.

    Drawn at 218 px tall (towers, flare and smoke sized for that height)
    and resized to the panel height so nothing ever pokes out of the frame.
    """
    H0 = 218
    im = Image.new("RGB", (w, H0), SKY_TOP)
    d = ImageDraw.Draw(im)
    x, y = 0, 0
    # Sky gradient in horizontal bands.
    for i in range(H0):
        t = i / max(H0 - 1, 1)
        r = int(SKY_TOP[0] + (SKY_BOT[0] - SKY_TOP[0]) * t)
        g = int(SKY_TOP[1] + (SKY_BOT[1] - SKY_TOP[1]) * t)
        b = int(SKY_TOP[2] + (SKY_BOT[2] - SKY_TOP[2]) * t)
        d.line([(x, y + i), (x + w, y + i)], fill=(r, g, b))
    # Low sun.
    cx, cy, r = x + int(w * 0.78), y + int(H0 * 0.42), 26
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(240, 196, 110))
    # Ground band.
    d.rectangle([x, y + H0 - 26, x + w, y + H0], fill=DARK)
    base = y + H0 - 26
    # Storage tanks (rounded silhouettes).
    for tx, tw, th in [(18, 120, 74), (150, 96, 58), (700, 130, 80), (838, 96, 62)]:
        d.rectangle([x + tx, base - th, x + tx + tw, base], fill=DARK)
        d.ellipse([x + tx, base - th - 10, x + tx + tw, base - th + 10], fill=DARK)
    # Distillation towers.
    for tx, tw, th in [(268, 34, 128), (316, 26, 104), (560, 30, 118)]:
        d.rectangle([x + tx, base - th, x + tx + tw, base], fill=DARK)
        d.polygon([(x + tx, base - th), (x + tx + tw, base - th),
                   (x + tx + tw // 2, base - th - 22)], fill=DARK)
    # Flare stack with flame.
    fx = x + 640
    d.rectangle([fx, base - 150, fx + 12, base], fill=DARK)
    d.polygon([(fx - 8, base - 150), (fx + 20, base - 150),
               (fx + 14, base - 186), (fx + 6, base - 168),
               (fx - 2, base - 182)], fill=FLAME)
    d.ellipse([fx - 4, base - 196, fx + 16, base - 176], fill=(246, 178, 60))
    # Smoke puffs drifting from a tower.
    for sx, sy, sr in [(300, base - 150, 14), (322, base - 168, 18), (348, base - 186, 22)]:
        d.ellipse([x + sx - sr, sy - sr, x + sx + sr, sy + sr], fill=(210, 205, 195))
    # Pipes along the ground.
    d.line([(x, base - 8), (x + w, base - 8)], fill=(70, 72, 84), width=3)
    d.line([(x, base - 16), (x + w, base - 16)], fill=(70, 72, 84), width=2)
    if h != H0:
        im = im.resize((w, h), Image.LANCZOS)
    return im


def draw_tariff_bars(draw, x, y, w, h):
    """Mini bar chart: tariff rates for China 20%, EU 15%, Japan 15%."""
    draw.rectangle([x, y, x + w, y + h], fill=(238, 232, 214))
    labels = [("CHINA", 20), ("EU", 15), ("JAPAN", 15)]
    bw, gap = 46, 34
    total = 3 * bw + 2 * gap
    ox = x + (w - total) // 2
    base = y + h - 22
    f_lab = font(SANS_B, 11)
    f_val = font(SANS_B, 13)
    for i, (name, val) in enumerate(labels):
        bx = ox + i * (bw + gap)
        bh = int((h - 40) * val / 20)
        draw.rectangle([bx, base - bh, bx + bw, base], fill=RED)
        vt = str(val) + "%"
        draw.text((bx + bw // 2 - draw.textlength(vt, font=f_val) // 2,
                   base - bh - 17), vt, font=f_val, fill=RED)
        draw.text((bx + bw // 2 - draw.textlength(name, font=f_lab) // 2,
                   base + 4), name, font=f_lab, fill=INK)


def draw_death_bar(draw, x, y, w, h):
    """One long bar standing for the leaked toll of nearly 500,000."""
    draw.rectangle([x, y, x + w, y + h], fill=(238, 232, 214))
    base = y + h - 22
    f_val = font(SANS_B, 14)
    vt = "NEARLY 500,000"
    draw.text((x + (w - draw.textlength(vt, font=f_val)) // 2, y + 5),
              vt, font=f_val, fill=RED)
    draw.rectangle([x + 16, base - 16, x + w - 16, base], fill=(52, 52, 60))
    f_lab = font(SANS, 11)
    lab = "Russian deaths, leaked figures"
    draw.text((x + (w - draw.textlength(lab, font=f_lab)) // 2, base + 4),
              lab, font=f_lab, fill=GREY)


def draw_fire(draw, x, y, w, h):
    """Flame over a dark tanker on the Cairo ring road."""
    draw.rectangle([x, y, x + w, y + h], fill=(238, 232, 214))
    base = y + h - 22
    # Road.
    draw.rectangle([x, base - 4, x + w, base + 2], fill=(52, 52, 60))
    # Tanker body.
    draw.rectangle([x + 40, base - 34, x + w - 40, base - 4], fill=DARK)
    draw.ellipse([x + w - 96, base - 34, x + w - 40, base - 4], fill=DARK)
    # Flame above the tanker.
    cx = x + w // 2
    draw.polygon([(cx - 28, base - 30), (cx - 10, base - 52),
                  (cx - 2, base - 40), (cx + 8, base - 56),
                  (cx + 18, base - 42), (cx + 28, base - 30)], fill=FLAME)
    draw.ellipse([cx - 9, base - 46, cx + 9, base - 30], fill=(246, 178, 60))
    f_lab = font(SANS, 11)
    lab = "Fuel tanker ablaze on the ring road"
    draw.text((x + (w - draw.textlength(lab, font=f_lab)) // 2, base + 4),
              lab, font=f_lab, fill=GREY)


def render(path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 36  # margin
    CW = W - 2 * M  # content width

    # ---- Masthead -------------------------------------------------------
    f_name = font(SERIF_B, 58)
    name = "THE CRIMSON MERIDIAN"
    d.text((W // 2 - d.textlength(name, font=f_name) // 2, 26),
           name, font=f_name, fill=INK)
    hline(d, M, W - M, 104, width=4)
    hline(d, M, W - M, 110, width=1)

    # Dateline strip.
    f_date = font(SANS_B, 16)
    left = "THURSDAY, 26 NOVEMBER 2026"
    mid = "WORLD NEWS IN ONE PAGE"
    right = "No. 330  ·  FREE"
    d.text((M, 120), left, font=f_date, fill=INK)
    d.text((W // 2 - d.textlength(mid, font=f_date) // 2, 120),
           mid, font=f_date, fill=RED)
    d.text((W - M - d.textlength(right, font=f_date), 120),
           right, font=f_date, fill=INK)
    hline(d, M, W - M, 148, width=2)

    # ---- Lead story -----------------------------------------------------
    y = 164
    f_kick = font(SANS_B, 16)
    d.text((M, y), "MIDDLE EAST  ·  ENERGY", font=f_kick, fill=RED)
    y += 26
    f_head = font(SERIF_B, 38)
    head_lines = ["Houthis claim strike on Ras Tanura",
                  "refinery as Brent tops $94 a barrel"]
    for line in head_lines:
        d.text((M, y), line, font=f_head, fill=INK)
        y += 46
    y += 6

    # Illustration panel.
    px, py, pw, ph = M, y, CW, 180
    d.rectangle([px - 2, py - 2, px + pw + 2, py + ph + 2], outline=RULE, width=2)
    img.paste(refinery_image(pw, ph), (px, py))
    y = py + ph + 8
    f_cap = font(SANS, 13)
    cap = "Ras Tanura, Saudi Arabia — the world's largest oil refinery."
    d.text((M, y), cap, font=f_cap, fill=GREY)
    y += 26

    # Lead body.
    f_body = font(SERIF, 20)
    lead = ("Yemen's Houthis said on Wednesday they attacked Saudi Arabia's "
            "Ras Tanura refinery and Riyadh's financial district. Saudi air "
            "defences said they shot down four drones over Ras Tanura; the "
            "claim is unconfirmed. Brent settled up 3.5% at $94.61 a barrel, "
            "WTI up 2% at $83.68.")
    y = para(d, lead, f_body, M, y, CW, 24)
    y += 10
    hline(d, M, W - M, y, width=2)
    y += 16

    # ---- Three columns --------------------------------------------------
    col_w = (CW - 2 * 24) // 3
    col_x = [M, M + col_w + 24, M + 2 * (col_w + 24)]
    f_ck = font(SANS_B, 14)
    f_ch = font(SERIF_B, 22)
    f_cb = font(SERIF, 16)

    columns = [
        ("TRADE  ·  WASHINGTON",
         "Trump proposes new tariffs on 14 partners",
         "USTR Jamieson Greer announced Section 301 tariffs on Wednesday: "
         "China 20%, rising to 40% if talks break down; the EU, Japan, South "
         "Korea and Switzerland 15%; also India, Indonesia, Vietnam, Taiwan, "
         "Thailand, Malaysia, Singapore, Bangladesh and Cambodia. Effective "
         "as early as January.",
         draw_tariff_bars),
        ("WAR IN UKRAINE",
         "Leaked data put Russian deaths near 500,000",
         "Leaked figures suggest Russia has lost nearly 500,000 people in "
         "the war in Ukraine, according to reports on Wednesday and "
         "Thursday. The figures are unverified and are presented as a leak, "
         "not a confirmed toll.",
         draw_death_bar),
        ("EGYPT",
         "Tanker crash and fire on Cairo ring road kills 30",
         "A fuel tanker crashed and ignited a huge fire on the highway "
         "circling Cairo, killing at least 30 people and injuring 15, "
         "officials said on Thursday.",
         draw_fire),
    ]

    top = y
    for i, (kicker, headline, body, art) in enumerate(columns):
        cx = col_x[i]
        cy = top
        d.text((cx, cy), kicker, font=f_ck, fill=RED)
        cy += 20
        for line in wrap(d, headline, f_ch, col_w):
            d.text((cx, cy), line, font=f_ch, fill=INK)
            cy += 26
        cy += 6
        art(d, cx, cy, col_w, 60)
        cy += 60 + 8
        cy = para(d, body, f_cb, cx, cy, col_w, 20)

    # ---- Footer ---------------------------------------------------------
    fy = 942
    hline(d, M, W - M, fy, width=2)
    f_foot = font(SANS, 13)
    brief = ("IN BRIEF — Colombia police free 20 people held hostage 17 hours "
             "in a supermarket raid  ·  Norway's top court voids "
             "climate-disputed oil licences  ·  Bangladesh raises the garment "
             "minimum wage 36% to 17,500 taka.")
    fy = para(d, brief, f_foot, M, fy + 10, CW, 18)
    f_sign = font(SANS_B, 13)
    sign = "THE CRIMSON MERIDIAN — Thursday 26 November 2026"
    d.text((W // 2 - d.textlength(sign, font=f_sign) // 2, fy + 6),
           sign, font=f_sign, fill=GREY)

    img.save(path, "PNG", optimize=True)


if __name__ == "__main__":
    render("entry.png")
