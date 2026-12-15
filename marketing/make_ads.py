#!/usr/bin/env python3
"""Dhulaai Meta ad creatives: 1080x1920 PNGs + one animated Reel MP4.
Run: python3 make_ads.py  (needs Pillow + ffmpeg)
Regenerate anytime prices/copy change."""
import math, os, subprocess, textwrap
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
INK = (16, 58, 66); TEAL = (14, 124, 134); AQUA = (23, 179, 194)
FOAM = (232, 246, 247); SUN = (255, 201, 77); WHITE = (255, 255, 255)
MUTED = (70, 105, 112)

FB = "/usr/share/fonts/noto/NotoSans-Bold.ttf"
FR = "/usr/share/fonts/noto/NotoSans-Regular.ttf"
def font(size, bold=True): return ImageFont.truetype(FB if bold else FR, size)

def wrap(draw, text, fnt, max_w):
    lines = []
    for para in text.split("\n"):
        words, cur = para.split(), ""
        for w in words:
            t = (cur + " " + w).strip()
            if draw.textlength(t, font=fnt) <= max_w: cur = t
            else: lines.append(cur); cur = w
        if cur: lines.append(cur)
    return lines

def gradient_bg(top=(234,248,249), bottom=(197,234,237)):
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(top[i] + (bottom[i]-top[i])*t) for i in range(3)))
    # soap bubbles
    for (x, y, r, a) in [(90, 320, 130, 55), (950, 520, 90, 45), (860, 1650, 150, 40), (140, 1500, 70, 50)]:
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)
        od.ellipse([x-r, y-r, x+r, y+r], outline=(23, 179, 194, a), width=6)
        od.ellipse([x-r//3, y-r//2, x-r//8, y-r//4], fill=(255, 255, 255, a))
        img.paste(Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB"), (0, 0))
    return img

def header(d, badge):
    # logo bubble
    d.ellipse([64, 64, 132, 132], fill=AQUA)
    d.ellipse([82, 80, 104, 102], fill=(191, 241, 246))
    d.text((150, 78), "Dhulaai", font=font(52), fill=INK)
    d.text((152, 140), "Laundry pickup  ·  Kathmandu", font=font(30, False), fill=MUTED)
    # badge top-right
    tw = d.textlength(badge, font=font(30))
    x2 = W - 64
    d.rounded_rectangle([x2-tw-44, 76, x2, 132], radius=28, fill=SUN)
    d.text((x2-tw-22, 88), badge, font=font(30), fill=(107, 74, 0))

def draw_lines(d, lines, fnt, x, y, gap, fill=INK, align="left"):
    for ln in lines:
        w = d.textlength(ln, font=fnt)
        xx = x if align == "left" else x + (880 - w) / 2
        d.text((xx, y), ln, font=fnt, fill=fill)
        y += gap
    return y

def price_badge(d, text, y):
    f = font(64)
    tw = d.textlength(text, font=f)
    x = (W - tw) / 2 - 44
    d.rounded_rectangle([x, y, x + tw + 88, y + 118], radius=59, fill=TEAL)
    d.text(((W - tw) / 2, y + 24), text, font=f, fill=WHITE)

def cta(d, text):
    f = font(46); tw = d.textlength(text, font=f)
    x = (W - tw) / 2 - 60
    d.rounded_rectangle([x, H - 210, x + tw + 120, H - 96], radius=57, fill=INK)
    d.text(((W - tw) / 2, H - 182), text, font=f, fill=WHITE)
    sub = "Book in under a minute"
    fw = d.textlength(sub, font=font(32, False))
    d.text(((W - fw) / 2, H - 78), sub, font=font(32, False), fill=MUTED)

def save(img, name):
    path = os.path.join(OUT, name); img.save(path); print(path, img.size)

# ---------- Ad 1: students / day-off pain ----------
img = gradient_bg(); d = ImageDraw.Draw(img)
header(d, "FOR STUDENTS")
y = draw_lines(d, wrap(d, "Laundry day is ruining your day off.", font(92), 880), font(92), 100, 340, 108)
y = draw_lines(d, wrap(d, "Clothes piled up? No drying space at the hostel?", font(42, False), 880), font(42, False), 100, y + 34, 56, MUTED)
price_badge(d, "from NPR 100 / kg", 860)
y = draw_lines(d, wrap(d, "Wash & fold picked up from your door in Kirtipur, Thamel, Baneshwor & across Kathmandu.", font(40), 880), font(40), 100, 1050, 54)
for i, (t, s) in enumerate([("1  Book a pickup time", "in under a minute"), ("2  We collect & wash", "dried and folded"), ("3  Back tomorrow", "clean, fresh, ready")]):
    yy = 1280 + i * 118
    d.rounded_rectangle([100, yy, 980, yy + 96], radius=24, fill=WHITE)
    d.text((132, yy + 16), t, font=font(40), fill=INK)
    d.text((132, yy + 58), "", font=font(30, False), fill=MUTED)
    sw = d.textlength(s, font=font(32, False))
    d.text((948 - sw, yy + 30), s, font=font(32, False), fill=TEAL)
cta(d, "Book Pickup")
save(img, "ad1-students-1080x1920.png")

# ---------- Ad 2: water / landlord / drying ----------
img = gradient_bg((240, 251, 252), (205, 238, 240)); d = ImageDraw.Draw(img)
header(d, "KATHMANDU")
y = draw_lines(d, wrap(d, "No water.\nNo drying space.\nNo problem.", font(96), 880), font(96), 100, 340, 112)
y = draw_lines(d, wrap(d, "Skip the rooftop drying struggle and the landlord complaints. We pick up, wash and deliver back folded.", font(42, False), 880), font(42, False), 100, y + 30, 58, MUTED)
price_badge(d, "NPR 100 / kg · 24 hrs", 1010)
bullets = ["Free pickup on orders over NPR 500", "Express same-day available", "Pay cash or online on delivery"]
yy = 1220
for b in bullets:
    d.ellipse([100, yy + 10, 128, yy + 38], fill=AQUA)
    d.text((150, yy), b, font=font(40), fill=INK); yy += 92
cta(d, "Book Pickup")
save(img, "ad2-no-water-1080x1920.png")

# ---------- Ad 3: simple price / how it works ----------
img = gradient_bg((16, 58, 66), (10, 92, 102)); d = ImageDraw.Draw(img)
d.ellipse([64, 64, 132, 132], fill=AQUA); d.ellipse([82, 80, 104, 102], fill=(191, 241, 246))
d.text((150, 78), "Dhulaai", font=font(52), fill=WHITE)
d.text((152, 140), "Laundry pickup  ·  Kathmandu", font=font(30, False), fill=(191, 230, 234))
y = draw_lines(d, wrap(d, "Fresh, folded clothes. Zero laundry day.", font(94), 880), font(94), 100, 330, 110, WHITE)
fw = d.textlength("from NPR 100/kg", font=font(64))
x = (W - fw) / 2 - 44
d.rounded_rectangle([x, 710, x + fw + 88, 828], radius=59, fill=SUN)
d.text(((W - fw) / 2, 734), "from NPR 100/kg", font=font(64), fill=INK)
steps = [("Book", "Pick a time that suits you"), ("Pickup", "We come to your door"), ("Delivered", "Clean & folded in 24 hours")]
yy = 920
for i, (t, s) in enumerate(steps, 1):
    d.ellipse([100, yy, 200, yy + 100], fill=WHITE)
    tw = d.textlength(str(i), font=font(52))
    d.text((150 - tw/2, yy + 22), str(i), font=font(52), fill=TEAL)
    d.text((230, yy + 8), t, font=font(48), fill=WHITE)
    d.text((232, yy + 66), s, font=font(34, False), fill=(191, 230, 234))
    yy += 150
f = font(46); tw = d.textlength("Book Pickup", font=f)
x = (W - tw) / 2 - 60
d.rounded_rectangle([x, H - 210, x + tw + 120, H - 96], radius=57, fill=WHITE)
d.text(((W - tw) / 2, H - 182), "Book Pickup", font=f, fill=INK)
save(img, "ad3-how-it-works-1080x1920.png")

# ---------- Reel MP4: 9s animated text, 30fps ----------
frames_dir = os.path.join(OUT, "_reel_frames"); os.makedirs(frames_dir, exist_ok=True)
scenes = [
    ("Laundry piling up?", "No water to wash.\nNo place to dry.", 0.0, 3.0),
    ("Dhulaai picks it up", "Book a pickup in Kathmandu\nin under a minute.", 3.0, 6.0),
    ("from NPR 100/kg", "Washed, dried & folded.\nBack in 24 hours.", 6.0, 9.0),
]
def ease(t): return 1 - (1 - t) ** 3
FPS, DUR = 30, 9.0
for n in range(int(FPS * DUR)):
    t = n / FPS
    img = gradient_bg(); d = ImageDraw.Draw(img)
    header(d, "REEL")
    # progress bar
    d.rounded_rectangle([100, 240, 980, 254], radius=7, fill=(207, 229, 231))
    d.rounded_rectangle([100, 240, 100 + 880 * (t / DUR), 254], radius=7, fill=TEAL)
    for (head, body, s0, s1) in scenes:
        if s0 <= t < s1:
            p = ease(min(1, (t - s0) / 0.7)); off = int((1 - p) * 60)
            lh = wrap(d, head, font(98), 880)
            draw_lines(d, lh, font(98), 100, 420 + off, 114)
            draw_lines(d, body.split("\n"), font(46, False), 100, 420 + off + len(lh) * 114 + 40, 62, MUTED)
            if "NPR" in head:
                price_badge(d, "Book Pickup", 1050)
            break
    # calendar / door visual boxes as simple graphic anchor
    yy = 1150 + int(math.sin(t * 1.4) * 12)
    d.rounded_rectangle([240, yy, 840, yy + 330], radius=36, fill=WHITE)
    d.rounded_rectangle([240, yy, 840, yy + 84], radius=36, fill=TEAL)
    d.text((280, yy + 22), "PICKUP TODAY", font=font(38), fill=WHITE)
    for i, lab in enumerate(["Morning", "Evening", "Tomorrow"]):
        by = yy + 120 + i * 68
        col = AQUA if i == 0 else (207, 229, 231)
        d.ellipse([290, by + 8, 322, by + 40], fill=col)
        d.text((346, by), lab, font=font(36), fill=INK)
    sub = "Free pickup over NPR 500"
    sw = d.textlength(sub, font=font(34, False))
    d.text(((W - sw) / 2, 1560), sub, font=font(34, False), fill=MUTED)
    f = font(46); tw = d.textlength("Book Pickup", font=f)
    x = (W - tw) / 2 - 60
    d.rounded_rectangle([x, H - 210, x + tw + 120, H - 96], radius=57, fill=INK)
    d.text(((W - tw) / 2, H - 182), "Book Pickup", font=f, fill=WHITE)
    img.save(os.path.join(frames_dir, f"f{n:04d}.png"))

mp4 = os.path.join(OUT, "reel-dhulaai-1080x1920.mp4")
subprocess.run(["ffmpeg", "-y", "-framerate", str(FPS), "-i", os.path.join(frames_dir, "f%04d.png"),
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-movflags", "+faststart", mp4],
               check=True, capture_output=True)
print(mp4)
import shutil; shutil.rmtree(frames_dir)
