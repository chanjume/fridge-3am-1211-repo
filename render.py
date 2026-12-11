"""Render entry.png locally with Pillow (grader only copies the PNG)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math

S = 2
W = 1024 * S
img = Image.new("RGB", (W, W), (7, 10, 28))
d = ImageDraw.Draw(img, "RGBA")

def X(v): return v * S
def box(x0, y0, x1, y1): return [X(x0), X(y0), X(x1), X(y1)]
def rr(x0, y0, x1, y1, r, **kw): d.rounded_rectangle(box(x0, y0, x1, y1), radius=X(r), **kw)
def el(x0, y0, x1, y1, **kw): d.ellipse(box(x0, y0, x1, y1), **kw)
def line(pts, fill, w=6): d.line([(X(x), X(y)) for x, y in pts], fill=fill, width=X(w), joint="curve")
def poly(pts, **kw): d.polygon([(X(x), X(y)) for x, y in pts], **kw)
def font(size, bold=True):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, X(size))
def text(x, y, s, size, fill, anchor="mm", bold=True):
    d.text((X(x), X(y)), s, font=font(size, bold), fill=fill, anchor=anchor)

# --- fridge interior: dark room, glowing cold box ---
for i in range(60):
    t = i / 60
    rr(38 + i * 0.4, 30 + i * 0.4, 986 - i * 0.4, 994 - i * 0.4, 46,
       fill=(int(18 + 90 * t), int(38 + 120 * t), int(70 + 130 * t)))
rr(62, 54, 962, 970, 38, fill=(196, 232, 242), outline=(240, 253, 255), width=X(6))
# cold glow from top light
glow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.polygon([(X(400), X(70)), (X(624), X(70)), (X(900), X(760)), (X(124), X(760))], fill=(255, 250, 190, 52))
img.paste(Image.alpha_composite(img.convert("RGBA"), glow.filter(ImageFilter.GaussianBlur(X(28)))).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")
rr(432, 66, 592, 98, 16, fill=(255, 244, 170), outline=(255, 255, 255), width=X(3))

# back wall vents + digital clock 3:00
for i in range(5):
    line([(92, 128 + i * 14), (210, 128 + i * 14)], (150, 195, 210, 160), 5)
rr(84, 196, 246, 258, 14, fill=(10, 24, 48), outline=(90, 200, 220), width=X(3))
text(165, 228, "3:00", 44, (110, 240, 255))
text(165, 282, "A.M.", 20, (20, 70, 100))

# sticky note, top right, slightly crooked look via layered rects
poly([(742, 118), (922, 100), (938, 252), (758, 272)], fill=(255, 226, 92), outline=(210, 170, 40))
el(826, 104, 850, 128, fill=(230, 60, 80), outline=(160, 30, 50), width=X(2))
text(840, 158, "FOR SUNDAY!", 30, (120, 70, 10))
text(840, 198, "DO NOT", 30, (190, 40, 50))
text(840, 234, "TOUCH — MOM", 25, (190, 40, 50))

# top shelf with small jars (background, low contrast)
line([(82, 330), (942, 330)], (140, 190, 205), 10)
line([(82, 338), (942, 338)], (235, 250, 255, 170), 3)
for (jx, col, lab) in [(300, (220, 70, 90), "JAM"), (392, (90, 180, 90), "PEAS"), (640, (240, 160, 50), "HONEY")]:
    rr(jx, 238, jx + 72, 330, 12, fill=col, outline=(255, 255, 255, 180), width=X(3))
    rr(jx + 6, 222, jx + 66, 244, 8, fill=(70, 90, 110))
    rr(jx + 10, 272, jx + 62, 306, 6, fill=(255, 248, 225))
    text(jx + 36, 289, lab, 15 if len(lab) > 3 else 17, (90, 70, 50))
# eggs gasping on top shelf right of honey
for ex in (742, 800):
    el(ex, 262, ex + 48, 330, fill=(255, 250, 240), outline=(210, 190, 170), width=X(3))
    el(ex + 13, 288, ex + 21, 300, fill=(40, 40, 60))
    el(ex + 29, 288, ex + 37, 300, fill=(40, 40, 60))
    el(ex + 18, 308, ex + 32, 324, fill=(120, 70, 60))

# main shelf
line([(82, 806), (942, 806)], (140, 190, 205), 12)
line([(82, 815), (942, 815)], (235, 250, 255, 170), 3)
# bottom shelf hint: lettuce + bottles, dim
el(120, 872, 300, 962, fill=(90, 170, 95))
el(165, 848, 262, 940, fill=(125, 205, 120))
for bx, col in [(700, (200, 60, 60)), (772, (240, 180, 60)), (844, (80, 140, 220))]:
    rr(bx, 868, bx + 52, 964, 12, fill=col)
    rr(bx + 16, 838, bx + 36, 872, 6, fill=col)
text(512, 930, "shhh… the fridge is asleep", 25, (70, 120, 145), bold=False)

# ============ MILK, the night guard, asleep on duty (left) ============
# shadow
el(96, 782, 262, 818, fill=(90, 140, 165, 110))
# carton body
poly([(112, 520), (176, 452), (240, 520)], fill=(245, 250, 255), outline=(150, 180, 200))
rr(112, 518, 240, 792, 10, fill=(250, 252, 255), outline=(150, 180, 200), width=X(4))
poly([(112, 520), (176, 452), (176, 792), (112, 792)], fill=(225, 240, 252))
rr(156, 438, 196, 464, 8, fill=(40, 110, 200))  # cap
rr(112, 640, 240, 792, 10, fill=(55, 130, 220))
text(176, 690, "MILK", 38, (255, 255, 255))
text(176, 730, "NIGHT GUARD", 14, (205, 230, 255))
# guard hat tilted
poly([(118, 512), (238, 486), (246, 516), (126, 540)], fill=(35, 55, 105))
el(162, 478, 196, 508, fill=(255, 205, 60), outline=(200, 150, 20), width=X(2))
text(179, 493, "★", 20, (120, 80, 0))
# sleeping face: closed curved eyes, small snore mouth
d.arc(box(132, 556, 164, 584), 15, 165, fill=(40, 50, 80), width=X(5))
d.arc(box(190, 556, 222, 584), 15, 165, fill=(40, 50, 80), width=X(5))
el(168, 596, 188, 618, fill=(150, 90, 90))
el(122, 592, 150, 612, fill=(255, 180, 190, 160))
el(204, 592, 232, 612, fill=(255, 180, 190, 160))
# arm drooping, flashlight off, pointing at floor
line([(238, 660), (282, 724)], (40, 50, 80), 11)
poly([(272, 716), (302, 700), (320, 736), (290, 752)], fill=(250, 190, 50), outline=(180, 130, 20))
text(268, 452, "z", 34, (90, 140, 190))
text(296, 414, "z", 46, (90, 140, 190))
text(332, 364, "Z", 60, (70, 120, 180))

# ============ CHEESE, the witness (right), pointing & gasping ============
el(756, 782, 946, 818, fill=(90, 140, 165, 110))
poly([(772, 792), (946, 792), (946, 560)], fill=(255, 196, 45), outline=(215, 150, 25))
poly([(772, 792), (946, 792), (946, 560)], outline=(215, 150, 25))
for (hx, hy, hr) in [(880, 700, 30), (918, 626, 20), (838, 756, 18), (922, 748, 15)]:
    el(hx - hr, hy - hr, hx + hr, hy + hr, fill=(240, 168, 32), outline=(210, 140, 20), width=X(3))
# wide eyes looking left at the cake
for ex in (852, 900):
    el(ex - 22, 640, ex + 22, 692, fill=(255, 255, 255), outline=(120, 85, 20), width=X(3))
    el(ex - 20, 656, ex - 2, 680, fill=(35, 35, 55))
    el(ex - 16, 658, ex - 8, 666, fill=(255, 255, 255))
line([(828, 630), (870, 618)], (120, 85, 20), 7)   # raised brows
line([(880, 618), (922, 630)], (120, 85, 20), 7)
el(862, 712, 896, 756, fill=(130, 60, 50), outline=(120, 85, 20), width=X(3))  # O mouth
# pointing arm toward the crumbs / missing slice, low and clear
line([(812, 738), (748, 724)], (120, 85, 20), 12)
el(728, 708, 760, 740, fill=(255, 196, 45), outline=(180, 125, 20), width=X(3))
line([(732, 720), (700, 712)], (180, 125, 20), 9)  # finger
# sweat / shock marks
for (sx, sy) in [(812, 596), (946, 540)]:
    poly([(sx, sy), (sx + 14, sy + 30), (sx - 14, sy + 30)], fill=(110, 200, 240))

# ============ THE CAKE, centre stage, pretending nothing happened ============
el(292, 770, 748, 826, fill=(90, 140, 165, 120))
# plate
el(286, 736, 754, 810, fill=(245, 250, 255), outline=(160, 195, 215), width=X(4))
el(326, 748, 714, 796, fill=(220, 238, 248))
# cake body: two layers
rr(330, 560, 700, 762, 26, fill=(255, 168, 196), outline=(215, 105, 150), width=X(4))
rr(330, 648, 700, 676, 10, fill=(255, 240, 220))          # cream stripe
rr(330, 706, 700, 730, 10, fill=(255, 240, 220))
# top surface
el(330, 500, 700, 600, fill=(255, 205, 224), outline=(215, 105, 150), width=X(4))
el(356, 516, 674, 584, fill=(255, 224, 238))
# frosting drips down the front
for dx, dl in [(352, 46), (412, 66), (478, 40), (548, 60), (612, 44), (662, 58)]:
    rr(dx, 556, dx + 34, 556 + dl, 16, fill=(255, 224, 238))
# cherries + sprinkles on top
for (cx, cy) in [(392, 538), (470, 522), (552, 520), (632, 540), (512, 552)]:
    line([(cx, cy - 8), (cx + 12, cy - 26)], (90, 140, 70), 4)
    el(cx - 17, cy - 17, cx + 17, cy + 17, fill=(225, 35, 70), outline=(170, 20, 50), width=X(3))
    el(cx - 9, cy - 11, cx + 1, cy - 3, fill=(255, 170, 190))
for i, (sx, sy, col) in enumerate([(420, 560, (60, 160, 230)), (500, 536, (250, 190, 40)),
                                   (590, 556, (90, 200, 120)), (452, 574, (170, 90, 220)),
                                   (640, 566, (60, 160, 230)), (372, 566, (250, 140, 40))]):
    line([(sx, sy), (sx + 16, sy + 7)], col, 6)

# --- the missing slice: wedge cut out of the front-right ---
poly([(700, 588), (700, 758), (596, 758), (612, 620)], fill=(214, 238, 248))  # empty space = shelf light
poly([(612, 620), (596, 758), (648, 758), (656, 636)], fill=(255, 222, 160), outline=(200, 145, 85))  # cut face
line([(604, 676), (652, 676)], (235, 110, 150), 14)
line([(600, 720), (650, 720)], (235, 110, 150), 14)
poly([(612, 620), (700, 588), (656, 636)], fill=(255, 240, 200), outline=(200, 145, 85))
# crumbs where the slice was, trailing right
for (cx, cy, cr) in [(664, 776, 9), (700, 786, 7), (736, 778, 6), (628, 788, 6), (768, 790, 5)]:
    el(cx - cr, cy - cr, cx + cr, cy + cr, fill=(235, 190, 130), outline=(200, 150, 90), width=X(2))

# guilty face: eyes sliding sideways toward the missing slice
for ex in (440, 528):
    el(ex - 34, 606, ex + 34, 668, fill=(255, 255, 255), outline=(150, 70, 105), width=X(4))
    el(ex + 6, 624, ex + 32, 656, fill=(40, 35, 60))       # pupils hard right
    el(ex + 14, 628, ex + 22, 638, fill=(255, 255, 255))
line([(404, 596), (470, 584)], (150, 70, 105), 8)           # worried brows
line([(496, 584), (562, 596)], (150, 70, 105), 8)
# small whistling-innocent mouth with frosting smear
el(468, 688, 500, 716, fill=(150, 70, 90), outline=(150, 70, 105), width=X(3))
poly([(492, 700), (536, 690), (540, 712), (498, 720)], fill=(255, 244, 250))  # frosting on cheek
el(516, 726, 534, 742, fill=(255, 244, 250))
el(382, 678, 424, 706, fill=(255, 130, 165, 170))           # blush
el(552, 678, 594, 706, fill=(255, 130, 165, 150))
# sweat drop flying off
poly([(612, 560), (632, 596), (592, 596)], fill=(110, 200, 240), outline=(70, 160, 210))
el(598, 584, 626, 612, fill=(110, 200, 240), outline=(70, 160, 210), width=X(2))

# left arm shrugging; right arm hiding the fork behind its back
line([(336, 668), (282, 612)], (150, 70, 105), 13)
el(262, 592, 298, 628, fill=(255, 205, 224), outline=(215, 105, 150), width=X(3))
line([(694, 668), (730, 706)], (150, 70, 105), 13)
# fork held up behind its back, frosting still on the tines
line([(730, 706), (748, 630)], (110, 130, 155), 10)
line([(726, 632), (772, 632)], (110, 130, 155), 8)
for fx in (-18, -6, 6, 18):
    line([(749 + fx, 632), (751 + fx, 586)], (110, 130, 155), 7)
el(742, 596, 776, 624, fill=(255, 190, 215), outline=(215, 105, 150), width=X(2))
el(714, 690, 748, 724, fill=(255, 205, 224), outline=(215, 105, 150), width=X(3))

# soft vignette
vig = Image.new("L", (W, W), 0)
vd = ImageDraw.Draw(vig)
vd.ellipse(box(-260, -260, 1284, 1284), fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(X(120)))
img = Image.composite(img, Image.new("RGB", (W, W), (5, 8, 24)), vig)

img = img.resize((1024, 1024), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("entry.png", img.size)
