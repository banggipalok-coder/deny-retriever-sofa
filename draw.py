#!/usr/bin/env python3
"""Local-only procedural drawing of entry.png (Pillow). Not used by grader."""
import math
import random
from pathlib import Path

from PIL import Image, ImageDraw

S = 2  # supersample factor; final 1024x1024
W = 1024 * S
OUT = Path(__file__).resolve().parent / "entry.png"

INK = (58, 36, 16)
WALL = (255, 243, 214)
WALL2 = (255, 230, 178)
FLOOR = (217, 160, 102)
FLOOR2 = (198, 140, 82)
RUG = (196, 84, 62)
RUG2 = (232, 145, 100)
SOFA = (42, 127, 127)
SOFA_D = (31, 107, 107)
SOFA_L = (86, 168, 168)
FABRIC_IN = (24, 84, 84)
GOLD = (232, 169, 61)
GOLD_D = (201, 126, 31)
GOLD_L = (247, 197, 100)
CREAM = (255, 240, 208)
FLUFF = (255, 255, 255)
FLUFF_SH = (214, 228, 238)
NOSE = (43, 30, 24)
PINK = (244, 160, 150)


def sc(v):
    return v * S


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def ell(d, x0, y0, x1, y1, fill, outline=INK, w=5):
    d.ellipse(box(x0, y0, x1, y1), fill=fill, outline=outline, width=sc(w))


def rrect(d, x0, y0, x1, y1, r, fill, outline=INK, w=5):
    d.rounded_rectangle(box(x0, y0, x1, y1), radius=sc(r), fill=fill,
                        outline=outline, width=sc(w))


def poly(d, pts, fill, outline=INK, w=5):
    d.polygon([(sc(x), sc(y)) for x, y in pts], fill=fill, outline=outline,
              width=sc(w))


def line(d, pts, fill=INK, w=5):
    d.line([(sc(x), sc(y)) for x, y in pts], fill=fill, width=sc(w), joint="curve")


def arc(d, x0, y0, x1, y1, a0, a1, fill=INK, w=5):
    d.arc(box(x0, y0, x1, y1), start=a0, end=a1, fill=fill, width=sc(w))


def cloud(d, cx, cy, r, outline=INK, w=4, shadow=True):
    """One fluff tuft: overlapping circles, white with pale shadow base."""
    if shadow:
        ell(d, cx - r, cy - r * 0.35, cx + r, cy + r * 0.75, FLUFF_SH,
            outline=None, w=0)
    for dx, dy, rr in [(-0.55, 0.15, 0.55), (0.0, -0.25, 0.7), (0.55, 0.15, 0.55),
                       (-0.25, 0.35, 0.5), (0.3, 0.35, 0.5)]:
        ell(d, cx + (dx - rr) * r, cy + (dy - rr) * r,
            cx + (dx + rr) * r, cy + (dy + rr) * r, FLUFF, outline=None, w=0)
    # outline pass: soft ink ring segments (simple: bottom arc + top bumps)
    arc(d, cx - r * 0.95, cy - r * 0.55, cx - r * 0.05, cy + r * 0.55, 90, 300,
        fill=outline, w=w)
    arc(d, cx - r * 0.55, cy - r * 0.95, cx + r * 0.55, cy + r * 0.25, 180, 360,
        fill=outline, w=w)
    arc(d, cx + r * 0.05, cy - r * 0.55, cx + r * 0.95, cy + r * 0.55, 240, 90,
        fill=outline, w=w)


# --- countable elements (title must match these) ---
AIR_TUFTS = [  # (cx, cy, r) drifting in the air
    (120, 210, 26), (250, 140, 20), (880, 170, 28), (790, 110, 18),
    (150, 360, 18), (905, 330, 22), (330, 250, 16), (700, 260, 16),
    (80, 500, 20), (950, 480, 18),
]
FLOOR_TUFTS = [
    (140, 880, 30), (300, 930, 24), (700, 920, 26), (860, 870, 30),
    (220, 800, 18), (800, 790, 18), (480, 950, 22), (620, 960, 18),
]
HEAD_TUFTS = [(512, 118, 30), (392, 300, 20)]  # on head + on ear
SPILL_TUFTS = [  # stuffing erupting from burst seam beside the dog
    (280, 345, 36), (745, 345, 36), (300, 475, 30), (725, 475, 30),
    (512, 358, 24),
]
RIP_TUFTS = [(235, 525, 24), (790, 525, 24)]  # stuffing poking from backrest rips
TORN_FLAPS = 4          # peeled fabric flaps at the burst seam
FLOOR_FABRIC = 2        # torn fabric scraps on the floor
SOFA_HALVES = 2
INTACT_CUSHIONS = 1
TOTAL_TUFTS = (len(AIR_TUFTS) + len(FLOOR_TUFTS) + len(HEAD_TUFTS)
               + len(SPILL_TUFTS) + len(RIP_TUFTS))


def draw():
    img = Image.new("RGB", (W, W), WALL)
    d = ImageDraw.Draw(img)

    # --- room ---
    d.rectangle(box(0, 0, 1024, 760), fill=WALL)
    d.rectangle(box(0, 700, 1024, 1024), fill=FLOOR)
    for i, y in enumerate(range(730, 1024, 48)):
        line(d, [(0, y), (1024, y)], fill=FLOOR2, w=3)
    # wall picture (crooked from the blast) + skirting
    d.rectangle(box(0, 692, 1024, 706), fill=WALL2)
    poly(d, [(760, 90), (920, 70), (930, 190), (770, 210)], (255, 255, 255), w=5)
    ell(d, 800, 105, 855, 160, (250, 200, 90), w=3)
    poly(d, [(775, 195), (835, 145), (880, 195)], (140, 190, 120), w=3)
    # rug
    ell(d, 90, 800, 934, 990, RUG, w=5)
    ell(d, 150, 825, 874, 968, RUG2, outline=None, w=0)

    # --- sofa: two torn halves ---
    # legs
    for x in (150, 840):
        rrect(d, x, 770, x + 34, 830, 8, (120, 80, 45), w=4)
    # seat base (split wide, sagging middle)
    poly(d, [(110, 640), (400, 670), (395, 790), (110, 790)], SOFA_D, w=6)
    poly(d, [(625, 670), (915, 640), (915, 790), (630, 790)], SOFA_D, w=6)
    # backrest halves leaning outward (inner tops dropped), wide burst gap
    poly(d, [(120, 368), (392, 402), (405, 660), (115, 645)], SOFA, w=7)
    poly(d, [(633, 402), (905, 368), (910, 645), (620, 660)], SOFA, w=7)
    # backrest inner shading + button tufts
    poly(d, [(150, 425), (365, 400), (375, 630), (150, 620)], SOFA_L, outline=None, w=0)
    poly(d, [(660, 400), (875, 425), (875, 620), (650, 630)], SOFA_L, outline=None, w=0)
    for cx, cy in [(220, 490), (310, 485), (720, 485), (810, 490), (220, 565), (810, 565)]:
        ell(d, cx - 9, cy - 9, cx + 9, cy + 9, SOFA_D, w=3)
    # jagged torn inner edges of each half (visible beside the dog)
    poly(d, [(390, 365), (425, 420), (398, 475), (428, 535), (402, 600),
             (405, 660), (390, 660)], FABRIC_IN, w=5)
    poly(d, [(635, 365), (600, 420), (627, 475), (597, 535), (623, 600),
             (620, 660), (635, 660)], FABRIC_IN, w=5)
    # armrests
    rrect(d, 70, 540, 180, 760, 36, SOFA, w=7)
    rrect(d, 845, 540, 955, 760, 36, SOFA, w=7)
    rrect(d, 88, 560, 162, 640, 26, SOFA_L, outline=None, w=0)
    rrect(d, 863, 560, 937, 640, 26, SOFA_L, outline=None, w=0)

    # burst seam: dark gap behind dog + big peeled flaps (4) sticking out
    poly(d, [(400, 365), (625, 365), (630, 670), (395, 670)], FABRIC_IN, w=5)
    flaps = [
        [(405, 400), (330, 320), (420, 470)],
        [(620, 400), (695, 320), (605, 470)],
        [(402, 540), (320, 520), (415, 600)],
        [(623, 540), (705, 520), (610, 600)],
    ]
    for f in flaps:
        poly(d, f, SOFA_L, w=6)
        line(d, [f[0], f[2]], fill=INK, w=3)
    # ripped stitching along torn edges
    for y in range(385, 640, 36):
        line(d, [(412, y), (428, y + 12)], fill=(255, 255, 255), w=4)
        line(d, [(613, y), (597, y + 12)], fill=(255, 255, 255), w=4)
    # secondary rips in each backrest half: jagged slit, stuffing bulging out
    for cx, cy, r in RIP_TUFTS:
        # dark jagged slit (thin zigzag band)
        poly(d, [(cx - 62, cy - 6), (cx - 34, cy - 20), (cx - 12, cy - 4),
                 (cx + 14, cy - 22), (cx + 38, cy - 6), (cx + 62, cy - 16),
                 (cx + 62, cy + 10), (cx + 34, cy + 22), (cx + 10, cy + 6),
                 (cx - 16, cy + 24), (cx - 40, cy + 8), (cx - 62, cy + 16)],
             FABRIC_IN, w=4)
        # two small peeled flaps at slit ends
        poly(d, [(cx - 62, cy - 6), (cx - 92, cy - 26), (cx - 60, cy + 14)], SOFA_L, w=4)
        poly(d, [(cx + 62, cy - 16), (cx + 92, cy - 34), (cx + 60, cy + 8)], SOFA_L, w=4)
        cloud(d, cx, cy, r)
    # explosion burst ticks in the air above the sofa corners
    for x0, y0, x1, y1 in [(255, 300, 225, 258), (770, 300, 800, 258),
                           (185, 380, 140, 365), (840, 380, 885, 365)]:
        line(d, [(x0, y0), (x1, y1)], fill=INK, w=6)
    # stuffing spilling from seam
    for cx, cy, r in SPILL_TUFTS:
        cloud(d, cx, cy, r)

    # --- the one intact cushion (pristine, untouched) on right seat ---
    rrect(d, 700, 560, 845, 700, 24, (244, 178, 66), w=6)
    rrect(d, 716, 576, 829, 684, 18, (250, 197, 100), outline=None, w=0)
    ell(d, 762, 618, 784, 640, (201, 126, 31), w=3)
    for cx, cy in [(716, 576), (829, 576), (716, 684), (829, 684)]:
        ell(d, cx - 5, cy - 5, cx + 5, cy + 5, (201, 126, 31), outline=None, w=0)

    # --- mound of exploded fluff the dog sits on (tall, bumpy, outlined) ---
    ell(d, 200, 690, 825, 845, FLUFF_SH, outline=None, w=0)
    mound = [(280, 730, 85), (390, 705, 100), (512, 690, 110), (635, 705, 100),
             (745, 730, 85), (340, 770, 90), (512, 775, 105), (685, 770, 90)]
    for cx, cy, r in mound:
        ell(d, cx - r, cy - r * 0.7, cx + r, cy + r * 0.7, FLUFF, outline=None, w=0)
    for cx, cy, r in mound[:5]:
        arc(d, cx - r, cy - r * 0.7, cx + r, cy + r * 0.7, 180, 360, fill=INK, w=5)
    arc(d, 195, 700, 500, 845, 120, 300, fill=INK, w=5)
    arc(d, 525, 700, 830, 845, 240, 60, fill=INK, w=5)
    arc(d, 380, 730, 645, 845, 150, 30, fill=INK, w=5)
    # inner fluff curls
    for cx, cy in [(320, 760), (512, 745), (700, 760), (415, 790), (610, 790)]:
        arc(d, cx - 28, cy - 16, cx + 28, cy + 16, 200, 340, fill=FLUFF_SH, w=5)
    # torn cushion shell edges peeking from mound (both sides)
    poly(d, [(230, 710), (305, 670), (335, 725), (260, 755)], SOFA, w=5)
    poly(d, [(795, 710), (720, 670), (690, 725), (765, 755)], SOFA_D, w=5)

    # --- DOG: huge, centre, sitting proudly on the mound ---
    # feathered tail: thick outlined curve curling up at viewer's left
    tail = [(380, 745), (305, 765), (252, 730), (238, 672), (262, 628)]
    line(d, tail, fill=INK, w=64)
    line(d, tail, fill=GOLD, w=50)
    ell(d, 244, 610, 282, 648, GOLD, w=5)  # rounded tail tip
    for x0, y0, x1, y1 in [(268, 700, 292, 716), (262, 660, 288, 672),
                           (300, 735, 322, 748)]:
        line(d, [(x0, y0), (x1, y1)], fill=GOLD_D, w=5)
    # body: wide sitting trapezoid, shoulders up (chest out)
    poly(d, [(415, 420), (610, 420), (690, 620), (700, 780), (325, 780),
             (335, 620)], GOLD, w=7)
    ell(d, 320, 600, 705, 800, GOLD, w=7)
    # neck connecting head to shoulders (no outline: blends into head+body)
    ell(d, 430, 340, 595, 500, GOLD, outline=None, w=0)
    # hind paws splayed wide in the fluff
    ell(d, 270, 735, 405, 805, GOLD_L, w=6)
    ell(d, 620, 735, 755, 805, GOLD_L, w=6)
    for px in (315, 350, 670, 705):
        line(d, [(px, 752), (px, 782)], fill=INK, w=4)
    # chest out (cream bib, smaller than body)
    ell(d, 435, 445, 590, 680, CREAM, w=5)
    # front legs planted straight and proud, paws sunk into fluff
    rrect(d, 438, 590, 498, 755, 24, GOLD, w=6)
    rrect(d, 528, 590, 588, 755, 24, GOLD, w=6)
    ell(d, 428, 730, 508, 782, GOLD_L, w=6)
    ell(d, 518, 730, 598, 782, GOLD_L, w=6)
    for px in (458, 480, 548, 570):
        line(d, [(px, 744), (px, 768)], fill=INK, w=4)
    # soft chest fur strokes
    for cx, cy in [(512, 535), (512, 575), (512, 615)]:
        arc(d, cx - 22, cy - 10, cx + 22, cy + 14, 200, 340, fill=GOLD_D, w=4)
    # front fluff bumps overlapping paw bottoms (paws sunk in)
    for cx, cy, r in [(360, 795, 55), (512, 805, 60), (665, 795, 55)]:
        ell(d, cx - r, cy - r * 0.55, cx + r, cy + r * 0.55, FLUFF, outline=None, w=0)
        arc(d, cx - r, cy - r * 0.55, cx + r, cy + r * 0.55, 180, 360, fill=INK, w=4)

    # ears: long, floppy, relaxed (behind head)
    poly(d, [(385, 190), (320, 250), (330, 420), (395, 450), (430, 300)],
         GOLD_D, w=6)
    poly(d, [(640, 190), (705, 250), (695, 420), (630, 450), (595, 300)],
         GOLD_D, w=6)
    poly(d, [(375, 260), (350, 380), (390, 410), (405, 300)], GOLD, outline=None, w=0)
    poly(d, [(650, 260), (675, 380), (635, 410), (620, 300)], GOLD, outline=None, w=0)

    # head: big, chin up
    ell(d, 365, 130, 660, 430, GOLD, w=7)
    ell(d, 390, 145, 635, 300, GOLD_L, outline=None, w=0)
    # forehead tuft of fur
    poly(d, [(470, 140), (512, 105), (554, 140), (535, 165), (512, 140),
             (489, 165)], GOLD_L, w=4)
    # muzzle
    ell(d, 425, 300, 600, 435, CREAM, w=6)
    # nose
    ell(d, 472, 315, 553, 368, NOSE, w=4)
    ell(d, 488, 322, 515, 338, (120, 100, 90), outline=None, w=0)
    line(d, [(512, 368), (512, 390)], fill=INK, w=5)
    # smug smile: big asymmetric smirk, viewer's-right side lifted high
    arc(d, 448, 368, 516, 420, 10, 115, fill=INK, w=7)
    arc(d, 508, 348, 602, 408, 45, 170, fill=INK, w=7)
    line(d, [(592, 366), (606, 350)], fill=INK, w=6)  # smirk flick up
    arc(d, 560, 385, 600, 415, 300, 80, fill=INK, w=4)  # cheek crease
    # cheek blush of innocence
    ell(d, 395, 330, 445, 362, PINK, outline=None, w=0)
    ell(d, 580, 330, 630, 362, PINK, outline=None, w=0)

    # eyes: half-lidded, pupils glancing sideways (away from damage)
    for ex in (445, 580):
        ell(d, ex - 36, 235, ex + 36, 292, (255, 255, 255), w=5)
        # pupil hard against viewer's-right edge = pointedly looking away
        ell(d, ex + 14, 248, ex + 34, 284, INK, outline=None, w=0)
        ell(d, ex + 21, 252, ex + 29, 263, (255, 255, 255), outline=None, w=0)
        # heavy lid covering top half (unbothered)
        poly(d, [(ex - 36, 232), (ex + 36, 232), (ex + 36, 258), (ex - 36, 262)],
             GOLD, outline=None, w=0)
        line(d, [(ex - 36, 260), (ex + 36, 256)], fill=INK, w=6)
        # flat, unbothered brow
        line(d, [(ex - 32, 218), (ex + 30, 214)], fill=INK, w=6)

    # --- fluff tufts in air / on dog / on floor ---
    for cx, cy, r in AIR_TUFTS:
        cloud(d, cx, cy, r)
    for cx, cy, r in HEAD_TUFTS:
        cloud(d, cx, cy, r)
    # torn fabric scraps on floor (2)
    poly(d, [(180, 845), (255, 825), (270, 865), (200, 885)], SOFA, w=5)
    poly(d, [(760, 900), (835, 880), (850, 920), (780, 940)], SOFA_D, w=5)
    for cx, cy, r in FLOOR_TUFTS:
        cloud(d, cx, cy, r)
    # a few single drifting wisps
    for cx, cy in [(210, 300), (830, 250), (620, 150), (400, 90)]:
        ell(d, cx - 14, cy - 8, cx + 14, cy + 8, FLUFF, w=3)

    img = img.resize((1024, 1024), Image.LANCZOS)
    img.save(OUT, optimize=True)
    print(f"wrote {OUT} tufts={TOTAL_TUFTS} flaps={TORN_FLAPS} "
          f"floor_fabric={FLOOR_FABRIC} halves={SOFA_HALVES} intact={INTACT_CUSHIONS}")


if __name__ == "__main__":
    draw()
