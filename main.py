"""Draw a flour-dusted kitchen robot proudly hoisting a lopsided loaf.

Everything is painted programmatically with PIL shapes at twice the final
resolution, then downscaled so edges stay soft and storybook-like.
"""

import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter

SIZE = 1024
S = 2  # supersampling factor
W = SIZE * S

CREAM = (255, 243, 214)
WALL_TOP = (250, 222, 178)
WALL_BOT = (244, 190, 138)
WOOD = (166, 104, 58)
WOOD_DARK = (128, 76, 42)
TEAL = (38, 150, 143)
TEAL_DARK = (24, 96, 96)
SCREEN = (23, 54, 63)
CORAL = (224, 102, 78)
GOLD = (244, 178, 84)
CRUST = (190, 112, 44)
CRUST_DARK = (146, 76, 30)
FLOUR = (255, 252, 244)


def sc(box):
    return tuple(v * S for v in box)


def rr(draw, box, radius, **kw):
    draw.rounded_rectangle(sc(box), radius=radius * S, **kw)


def ell(draw, box, **kw):
    draw.ellipse(sc(box), **kw)


def line(draw, pts, fill, width):
    draw.line([(x * S, y * S) for x, y in pts], fill=fill, width=width * S, joint="curve")


def poly(draw, pts, **kw):
    draw.polygon([(x * S, y * S) for x, y in pts], **kw)


def blob(draw, cx, cy, r, fill, rng, squash=0.75):
    """An irregular soft splat made of overlapping circles."""
    for _ in range(9):
        a = rng.uniform(0, math.tau)
        d = rng.uniform(0, r * 0.55)
        rr_ = r * rng.uniform(0.35, 0.7)
        x, y = cx + math.cos(a) * d, cy + math.sin(a) * d * squash
        ell(draw, (x - rr_, y - rr_ * squash, x + rr_, y + rr_ * squash), fill=fill)


def vertical_gradient(top, bottom):
    img = Image.new("RGB", (W, W))
    d = ImageDraw.Draw(img)
    for y in range(W):
        t = y / W
        d.line([(0, y), (W, y)], fill=tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)))
    return img


def draw_kitchen(img, rng):
    d = ImageDraw.Draw(img, "RGBA")
    # faint wall tiles
    for x in range(0, SIZE, 128):
        line(d, [(x, 0), (x, 800)], (255, 255, 255, 42), 3)
    for y in range(64, 800, 128):
        line(d, [(0, y), (SIZE, y)], (255, 255, 255, 42), 3)
    # arched window, left, with morning sun
    rr(d, (58, 92, 272, 430), 100, fill=(255, 236, 190), outline=WOOD, width=14 * S)
    ell(d, (120, 150, 216, 246), fill=(255, 205, 92))
    ell(d, (86, 300, 196, 356), fill=(255, 250, 235, 220))
    ell(d, (150, 282, 262, 340), fill=(255, 250, 235, 220))
    line(d, [(165, 100), (165, 424)], WOOD, 10)
    line(d, [(66, 268), (264, 268)], WOOD, 10)
    # bunting across the top
    line(d, [(250, 46), (512, 96), (800, 40)], WOOD_DARK, 4)
    flags = [CORAL, TEAL, GOLD, (238, 150, 160), TEAL, CORAL, GOLD]
    for i, c in enumerate(flags):
        x = 300 + i * 66
        y = 62 + int(26 * math.sin(i / 6 * math.pi))
        poly(d, [(x, y), (x + 44, y - 4), (x + 22, y + 52)], fill=c)
    # shelf with jars, right, clear of the loaf board
    rr(d, (830, 352, 988, 378), 10, fill=WOOD)
    for jx, col, h in [(844, (196, 96, 70), 118), (922, (120, 170, 130), 88)]:
        rr(d, (jx, 352 - h, jx + 54, 354), 14, fill=col)
        rr(d, (jx - 3, 352 - h - 16, jx + 57, 352 - h + 4), 8, fill=WOOD_DARK)
        ell(d, (jx + 10, 352 - h + 18, jx + 26, 352 - h + 52), fill=(255, 255, 255, 90))
    # hanging pan + utensils, right
    line(d, [(880, 430), (880, 486)], WOOD_DARK, 8)
    ell(d, (816, 482, 944, 610), fill=(90, 96, 104))
    ell(d, (838, 504, 922, 588), fill=(128, 136, 146))
    ell(d, (862, 528, 898, 564), fill=(170, 178, 188))
    # counter
    poly(d, [(0, 806), (SIZE, 806), (SIZE, SIZE), (0, SIZE)], fill=WOOD)
    poly(d, [(0, 806), (SIZE, 806), (SIZE, 842), (0, 842)], fill=(196, 132, 76))
    for y in (896, 956):
        line(d, [(0, y), (SIZE, y)], (140, 84, 46, 160), 5)
    # woven mat under the robot's feet
    ell(d, (268, 896, 756, 976), fill=(232, 120, 100, 190))
    ell(d, (308, 908, 716, 964), fill=(240, 150, 118, 190))
    ell(d, (356, 918, 668, 954), fill=(232, 120, 100, 160))
    # tipped flour sack, left of robot, spilling
    poly(d, [(96, 806), (150, 668), (252, 640), (286, 806)], fill=(238, 222, 192))
    poly(d, [(150, 668), (252, 640), (262, 690), (160, 716)], fill=(222, 200, 164))
    # wheat emblem printed on the sack
    line(d, [(194, 792), (194, 724)], (190, 130, 60), 6)
    for gy in (736, 754, 772):
        ell(d, (168, gy - 12, 196, gy + 8), fill=(222, 164, 76))
        ell(d, (192, gy - 12, 220, gy + 8), fill=(222, 164, 76))
    blob(d, 292, 816, 58, FLOUR, rng, squash=0.32)
    blob(d, 196, 838, 44, FLOUR, rng, squash=0.3)
    # mixing bowl + rolling pin, right
    poly(d, [(742, 762), (940, 762), (902, 850), (780, 850)], fill=TEAL)
    ell(d, (742, 736, 940, 788), fill=TEAL_DARK)
    ell(d, (766, 744, 916, 780), fill=FLOUR)
    line(d, [(742, 922), (946, 892)], (222, 176, 118), 34)
    line(d, [(716, 926), (756, 920)], WOOD_DARK, 16)
    line(d, [(928, 894), (968, 888)], WOOD_DARK, 16)
    blob(d, 836, 916, 30, (255, 252, 244, 200), rng, squash=0.4)


def draw_loaf_and_board(img, rng):
    """The lopsided loaf on its board, drawn on a layer and tilted."""
    layer = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    # board
    rr(d, (196, 318, 828, 372), 26, fill=(196, 132, 76), outline=WOOD_DARK, width=6 * S)
    for x in (300, 512, 724):
        line(d, [(x, 326), (x - 18, 364)], (160, 100, 54), 5)
    # loaf body: tall proud bulge on the left, sagging away to the right
    pts = [(252, 330), (258, 238), (318, 158), (430, 104), (560, 108),
           (676, 150), (756, 224), (772, 292), (736, 330)]
    poly(d, pts, fill=CRUST)
    # baked shading: darker base, golden crown highlight
    ell(d, (252, 282, 772, 352), fill=(160, 88, 36, 90))
    ell(d, (300, 116, 640, 252), fill=(226, 152, 70, 200))
    ell(d, (340, 122, 560, 206), fill=(244, 186, 102, 190))
    # the sagging right cheek, drooping over the board edge
    ell(d, (688, 248, 788, 352), fill=(184, 106, 42))
    ell(d, (700, 292, 780, 348), fill=(160, 88, 36, 110))
    # scoring slashes with pale crumb showing
    for (x, y, ln) in [(356, 168, 92), (470, 140, 104), (584, 160, 92)]:
        line(d, [(x, y + 30), (x + ln, y + 4)], (146, 76, 30), 19)
        line(d, [(x + 6, y + 23), (x + ln - 8, y - 1)], (255, 232, 190), 14)
    # flour dusting on the crust
    for _ in range(46):
        x = rng.uniform(290, 740)
        y = rng.uniform(120, 300)
        r = rng.uniform(3, 10)
        ell(d, (x - r, y - r * 0.6, x + r, y + r * 0.6), fill=(255, 250, 238, 150))
    blob(d, 420, 150, 34, (255, 250, 238, 120), rng, squash=0.45)
    # steam curls rising off the warm loaf
    for cx in (400, 540, 660):
        pts = [(cx + 26 * math.sin(t / 46 * math.pi), 96 - t) for t in range(0, 92, 8)]
        line(d, pts, (255, 255, 255, 170), 9)
    tilted = layer.rotate(7, resample=Image.BICUBIC, center=(512 * S, 330 * S))
    img.paste(tilted, (0, 0), tilted)


def draw_robot(img, rng):
    d = ImageDraw.Draw(img, "RGBA")
    # soft shadow on the counter
    ell(d, (300, 902, 724, 972), fill=(90, 50, 26, 110))
    # arms first, reaching up to grip the board
    line(d, [(392, 690), (286, 520), (252, 392)], TEAL_DARK, 52)
    line(d, [(632, 690), (742, 524), (776, 400)], TEAL_DARK, 52)
    line(d, [(392, 690), (286, 520), (252, 392)], TEAL, 36)
    line(d, [(632, 690), (742, 524), (776, 400)], TEAL, 36)
    # body
    rr(d, (366, 614, 658, 918), 96, fill=TEAL, outline=TEAL_DARK, width=8 * S)
    ell(d, (398, 640, 520, 820), fill=(255, 255, 255, 52))
    # apron, well dusted
    poly(d, [(428, 650), (596, 650), (632, 900), (392, 900)], fill=(255, 248, 230))
    poly(d, [(428, 650), (596, 650), (606, 716), (418, 716)], fill=(246, 232, 202))
    line(d, [(428, 650), (392, 900)], (214, 192, 152), 6)
    line(d, [(596, 650), (632, 900)], (214, 192, 152), 6)
    rr(d, (462, 786, 562, 866), 18, fill=(250, 238, 214), outline=(214, 192, 152), width=5 * S)
    # little heart stitched on the pocket
    ell(d, (488, 806, 514, 832), fill=CORAL)
    ell(d, (510, 806, 536, 832), fill=CORAL)
    poly(d, [(490, 824), (534, 824), (512, 856)], fill=CORAL)
    # flour handprints and smears on the apron
    blob(d, 452, 748, 30, FLOUR, rng)
    blob(d, 580, 826, 36, FLOUR, rng)
    blob(d, 512, 706, 22, (255, 255, 255, 220), rng)
    # feet
    rr(d, (398, 900, 496, 946), 22, fill=TEAL_DARK)
    rr(d, (528, 900, 626, 946), 22, fill=TEAL_DARK)
    blob(d, 446, 916, 20, FLOUR, rng, squash=0.5)
    # neck + head
    rr(d, (472, 584, 552, 640), 16, fill=TEAL_DARK)
    rr(d, (322, 372, 702, 622), 118, fill=(255, 240, 214), outline=TEAL_DARK, width=8 * S)
    # ear caps
    ell(d, (292, 466, 348, 546), fill=CORAL, outline=TEAL_DARK, width=6 * S)
    ell(d, (676, 466, 732, 546), fill=CORAL, outline=TEAL_DARK, width=6 * S)
    # face screen
    rr(d, (366, 412, 658, 586), 92, fill=SCREEN)
    ell(d, (392, 428, 520, 500), fill=(255, 255, 255, 36))
    # left eye wide and glowing, right eye squinting with pride
    ell(d, (414, 452, 476, 526), fill=(255, 214, 110))
    ell(d, (432, 466, 458, 502), fill=(255, 246, 214))
    d.arc(sc((536, 452, 618, 522)), start=205, end=335, fill=(255, 214, 110), width=15 * S)
    # rosy cheeks + proud open smile
    ell(d, (396, 524, 456, 562), fill=(244, 140, 120, 200))
    ell(d, (576, 524, 636, 562), fill=(244, 140, 120, 200))
    d.pieslice(sc((470, 500, 556, 578)), start=15, end=165, fill=(255, 240, 214))
    ell(d, (492, 542, 534, 570), fill=CORAL)
    # flour on the head: a splat on top, a smear on one cheek
    blob(d, 430, 388, 52, FLOUR, rng, squash=0.55)
    blob(d, 606, 402, 34, FLOUR, rng, squash=0.6)
    blob(d, 640, 556, 24, (255, 255, 255, 230), rng)
    # a single floury cowlick where the board nearly bonks the head
    blob(d, 512, 380, 30, FLOUR, rng, squash=0.5)
    # hands gripping the board (drawn over it, floury fingers)
    for hx, hy in [(248, 386), (780, 394)]:
        ell(d, (hx - 42, hy - 34, hx + 42, hy + 40), fill=TEAL, outline=TEAL_DARK, width=6 * S)
        for fx in (-24, 0, 24):
            ell(d, (hx + fx - 13, hy - 52, hx + fx + 13, hy - 16), fill=TEAL, outline=TEAL_DARK, width=5 * S)
        blob(d, hx, hy + 4, 24, FLOUR, rng)


def draw_sparkles(img, rng):
    d = ImageDraw.Draw(img, "RGBA")
    for (x, y, r) in [(168, 520, 22), (864, 210, 26), (796, 660, 18), (214, 180, 16), (900, 470, 15)]:
        poly(d, [(x, y - r), (x + r * 0.28, y - r * 0.28), (x + r, y),
                 (x + r * 0.28, y + r * 0.28), (x, y + r),
                 (x - r * 0.28, y + r * 0.28), (x - r, y),
                 (x - r * 0.28, y - r * 0.28)], fill=(255, 214, 110, 235))
    # flour motes drifting in the warm light
    for _ in range(70):
        x, y = rng.uniform(40, 984), rng.uniform(60, 860)
        r = rng.uniform(2.5, 6)
        ell(d, (x - r, y - r, x + r, y + r), fill=(255, 255, 255, rng.randint(70, 170)))


def render():
    rng = random.Random(20261214)
    img = vertical_gradient(WALL_TOP, WALL_BOT)
    draw_kitchen(img, rng)
    draw_robot(img, rng)          # arms + body + head under the board
    draw_loaf_and_board(img, rng)  # loaf held high above the head
    # hands must grip over the board, so repaint just the hands
    d = ImageDraw.Draw(img, "RGBA")
    for hx, hy in [(248, 386), (780, 394)]:
        ell(d, (hx - 42, hy - 34, hx + 42, hy + 40), fill=TEAL, outline=TEAL_DARK, width=6 * S)
        for fx in (-24, 0, 24):
            ell(d, (hx + fx - 13, hy - 52, hx + fx + 13, hy - 16), fill=TEAL, outline=TEAL_DARK, width=5 * S)
        blob(d, hx, hy + 4, 24, FLOUR, rng)
    draw_sparkles(img, rng)
    img = img.resize((SIZE, SIZE), Image.LANCZOS)
    # gentle warm vignette
    vig = Image.new("L", (SIZE, SIZE), 0)
    vd = ImageDraw.Draw(vig)
    vd.ellipse((-260, -260, SIZE + 260, SIZE + 260), fill=255)
    vig = vig.filter(ImageFilter.GaussianBlur(180))
    dark = Image.new("RGB", (SIZE, SIZE), (120, 64, 32))
    img = Image.composite(img, dark, vig.point(lambda v: int(90 + v * 0.65)))
    return img


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.png")
    render().save(path, "PNG", optimize=True)
    os.chmod(path, 0o644)
    print(path)


if __name__ == "__main__":
    main()
