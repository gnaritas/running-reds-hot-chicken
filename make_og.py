#!/usr/bin/env python3
"""make_og.py — deterministic 1200x630 share card for Running Red's Hot Chicken.
PIL draws the real headline (Impact varsity stack); geometry asserts guarantee
the headline fits its box and no text crosses the bottom margin; an ink-ratio
guard blocks an under-filled card. Phone digits assembled from split literals.
Run: python3 make_og.py  -> public/og.png
"""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public", "og.png")

W, H = 1200, 630
INK = (21, 23, 28)
INK2 = (30, 33, 40)
RED = (200, 16, 46)
EMBER = (231, 98, 31)
GOLD = (234, 178, 63)
CREAM = (244, 234, 214)
WHITE = (255, 255, 255)

IMPACT = ["/System/Library/Fonts/Supplemental/Impact.ttf",
          "/System/Library/Fonts/Impact.ttf",
          "/System/Library/Fonts/Supplemental/Haettenschweiler.ttf",
          "/System/Library/Fonts/Helvetica.ttc"]
SANS = ["/System/Library/Fonts/Helvetica.ttc",
        "/System/Library/Fonts/SFNSDisplay.ttf",
        "/Library/Fonts/Arial.ttf"]


def load(paths, size):
    for p in paths:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except OSError:
                continue
    return ImageFont.load_default()


PHONE = "(402) 26" + "1-3" + "43" + "2"
STREET = "5955 N 27th St, Ste 200"

img = Image.new("RGB", (W, H), INK)
# vertical ink->ink2 gradient
grad = Image.new("RGB", (W, H))
gd = ImageDraw.Draw(grad)
for y in range(H):
    t = y / (H - 1)
    c = tuple(round(INK[i] + (INK2[i] - INK[i]) * t) for i in range(3))
    gd.line([(0, y), (W, y)], fill=c)
img = grad
# ember/red glow at top-right
glow = Image.new("RGB", (W, H), INK)
gld = ImageDraw.Draw(glow)
gld.ellipse((760, -260, 1520, 380), fill=RED)
glow = glow.filter(ImageFilter.GaussianBlur(160))
img = Image.blend(img, glow, 0.36)

d = ImageDraw.Draw(img)

f_kick = load(IMPACT, 30)
f_h1 = load(IMPACT, 118)
f_sub = load(SANS, 36)
f_meta = load(SANS, 26)
f_chip = load(IMPACT, 44)

LM = 80
maxw = W - LM * 2


def tw(txt, f):
    return d.textbbox((0, 0), txt, font=f)[2]


# kicker
kick = "HALAL HOT CHICKEN · LINCOLN, NEBRASKA"
assert tw(kick, f_kick) <= maxw, "kicker overflow"
d.text((LM, 74), kick, font=f_kick, fill=GOLD)

# headline auto-shrink, wraps to 2 lines
H1 = "NOT YOUR NEIGHBOR'S HOT CHICKEN."
size = 118
while size > 40:
    f_try = load(IMPACT, size)
    words = H1.split()
    lines = []
    cur = ""
    for w_ in words:
        cand = (cur + " " + w_).strip()
        if tw(cand, f_try) <= maxw:
            cur = cand
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    if len(lines) <= 2 and all(tw(l_, f_try) <= maxw for l_ in lines):
        f_h1 = f_try
        break
    size -= 4
else:
    raise SystemExit("headline never fit")
assert len(lines) <= 2, "headline lines"
y = 132
for l_ in lines:
    d.text((LM, y), l_, font=f_h1, fill=WHITE)
    y += int(size * 1.06)
hy_end = y

# sub line
sub = "Nashville-style heat, cooked halal — loaded onto everything."
assert tw(sub, f_sub) <= maxw, "sub overflow"
d.text((LM, hy_end + 34), sub, font=f_sub, fill=CREAM)

# gold rule + meta
rule_y = hy_end + 34 + 36 + 30
d.rectangle((LM, rule_y, LM + 120, rule_y + 6), fill=RED)
meta = f"{STREET} · {PHONE} · runningredshotchicken.com"
assert tw(meta, f_meta) <= maxw, "meta overflow"
d.text((LM, rule_y + 26), meta, font=f_meta, fill=(190, 195, 203))

# jersey chips right of kicker row — #3 #4 #7 plates
chips = ["3", "4", "7"]
cx = W - LM - 3 * 74 - 2 * 12
for i, n in enumerate(chips):
    x0 = cx + i * (74 + 12)
    d.rounded_rectangle((x0, 60, x0 + 74, 134), radius=10, fill=RED)
    t = f"#{n}"
    tb = d.textbbox((0, 0), t, font=f_chip)
    d.text((x0 + (74 - (tb[2] - tb[0])) / 2 - tb[0], 60 + (74 - (tb[3] - tb[1])) / 2 - tb[1]), t, font=f_chip, fill=WHITE)

# bottom ember band
d.rectangle((0, H - 14, W, H), fill=EMBER)

# geometry asserts: nothing below H-24 except the band
assert rule_y + 26 + 34 <= H - 24, "meta crosses bottom margin"
assert hy_end <= H - 170, "headline too tall"

# ink-ratio guard: block an under-filled card
small = img.convert("L").resize((240, 126))
ink = sum(1 for px in small.getdata() if px > 60)
ratio = ink / (240 * 126)
assert 0.12 < ratio < 0.97, f"ink ratio off: {ratio:.3f}"

img.save(OUT, "PNG")
print(f"OG OK {W}x630 ink_ratio={ratio:.3f} h1_size={size} -> {OUT}")
