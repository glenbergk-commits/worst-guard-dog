#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Draw the entry picture for "World's Worst Guard Dog: The Snack Heist".

The whole scene is painted with Pillow from fixed coordinates, so
every run of this script writes the exact same bytes.  There is no
randomness anywhere: if a point looks chosen, it was chosen, once,
by hand, and written down here.

The joke, in one frame: night in a kitchen.  A raccoon has come for
the cookie jar on the counter, and the house's guard dog -- a huge,
beaming lump of a dog -- is not stopping him.  The dog has become a
step ladder.  He stands tall with his front paws on the counter,
grinning with dopey pride, tail wagging hard, while the raccoon
rides on his head, leans out over the jar, cheeks already stuffed
with cookies, and hauls out one more.  Not a word appears anywhere
in the picture: no labels, no signs, no lettering on the jar.

Layout is drawn on a 1024 by 1024 stage and rendered at twice that
size, then shrunk back, which keeps the outlines smooth.
"""

from PIL import Image, ImageDraw

SS = 2                      # supersampling factor
W = 1024 * SS               # canvas edge in device pixels
OUTLINE = (58, 36, 20)      # warm dark brown used for every outline


def P(*pts):
    """Scale a flat run of stage coordinates to device pixels."""
    return tuple(int(v * SS) for v in pts)


def box(x0, y0, x1, y1):
    return [x0 * SS, y0 * SS, x1 * SS, y1 * SS]


def draw_cookie(d, cx, cy, r, body=(222, 164, 92), chips=((-.35, -.2),
                (.3, -.35), (.05, .25), (-.25, .4), (.4, .3))):
    """One round cookie with chocolate chips at fixed offsets."""
    d.ellipse(box(cx - r, cy - r, cx + r, cy + r), fill=body,
              outline=OUTLINE, width=5 * SS)
    for fx, fy in chips:
        cr = max(3, r // 5)
        x, y = cx + fx * r, cy + fy * r
        d.ellipse(box(x - cr, y - cr, x + cr, y + cr), fill=(96, 58, 30))


def draw_star(d, cx, cy, r, fill=(255, 236, 170)):
    """A small four-point sparkle, for the night window."""
    pts = [(cx, cy - r), (cx + r * 0.28, cy - r * 0.28), (cx + r, cy),
           (cx + r * 0.28, cy + r * 0.28), (cx, cy + r),
           (cx - r * 0.28, cy + r * 0.28), (cx - r, cy),
           (cx - r * 0.28, cy - r * 0.28)]
    d.polygon([P(*p) for p in pts for p in [p]], fill=fill)


def scene():
    img = Image.new("RGB", (W, W), (43, 66, 88))
    d = ImageDraw.Draw(img)

    # ---- kitchen wall and floor -------------------------------------
    d.rectangle(box(0, 0, 1024, 700), fill=(46, 74, 94))          # wall
    d.rectangle(box(0, 700, 1024, 1024), fill=(122, 80, 46))      # floor
    for x in (150, 420, 700, 950):                                # floor seams
        d.line(P(x, 706, x - 30, 1024), fill=(100, 64, 36), width=5 * SS)

    # ---- window with a crescent moon, top right ----------------------
    d.rounded_rectangle(box(742, 52, 988, 268), 18 * SS,
                        fill=(24, 38, 62), outline=(214, 186, 140),
                        width=8 * SS)
    d.line(P(865, 56, 865, 264), fill=(214, 186, 140), width=7 * SS)
    d.line(P(746, 160, 984, 160), fill=(214, 186, 140), width=7 * SS)
    d.ellipse(box(782, 84, 856, 158), fill=(250, 230, 160))       # moon
    d.ellipse(box(812, 74, 880, 148), fill=(24, 38, 62))          # bite
    draw_star(d, 925, 105, 17)
    draw_star(d, 800, 215, 12)
    draw_star(d, 940, 220, 10)

    # ---- counter and cabinets ----------------------------------------
    d.rectangle(box(430, 596, 1024, 1024), fill=(110, 148, 96))   # cabinets
    d.rectangle(box(414, 556, 1024, 600), fill=(243, 226, 192))   # counter top
    d.line(P(414, 600, 1024, 600), fill=OUTLINE, width=6 * SS)
    for x0 in (486, 700, 880):                                    # cabinet doors
        d.rounded_rectangle(box(x0, 650, x0 + 168, 830), 12 * SS,
                            outline=(74, 104, 62), width=6 * SS)
        d.ellipse(box(x0 + 128, 726, x0 + 152, 750), fill=(60, 46, 30))
    d.rectangle(box(430, 880, 1024, 1024), fill=(96, 130, 84))    # kick plate

    # ---- cookie jar on the counter ------------------------------------
    jar = (618, 372, 838, 560)
    d.rounded_rectangle(box(*jar), 46 * SS, fill=(208, 230, 238),
                        outline=OUTLINE, width=8 * SS)
    draw_cookie(d, 676, 500, 40)                                  # cookies inside
    draw_cookie(d, 742, 516, 44)
    draw_cookie(d, 706, 452, 38)
    d.ellipse(box(606, 348, 850, 402), fill=(228, 242, 246),
              outline=OUTLINE, width=8 * SS)                      # open rim
    d.rounded_rectangle(box(872, 470, 962, 560), 20 * SS,         # lid, leaning
                        fill=(196, 84, 60), outline=OUTLINE, width=7 * SS)
    d.ellipse(box(898, 442, 936, 478), fill=(196, 84, 60),
              outline=OUTLINE, width=6 * SS)                      # lid knob

    # spilt cookies and crumbs on the counter
    draw_cookie(d, 520, 540, 26)
    draw_cookie(d, 580, 552, 20)
    for (x, y, r) in ((486, 566, 5), (548, 574, 4), (610, 570, 5),
                      (496, 528, 4)):
        d.ellipse(box(x - r, y - r, x + r, y + r), fill=(196, 140, 80))

    # ---- the dog: a proud step ladder ---------------------------------
    fur = (233, 168, 76)
    fur_dark = (196, 128, 52)
    # wagging tail sweeping out at the lower left, with motion arcs
    wag = [(196, 812), (128, 862), (76, 838), (64, 772)]
    d.line([P(*p) for p in wag], fill=fur_dark, width=54 * SS, joint="curve")
    d.line([P(*p) for p in wag], fill=fur, width=36 * SS, joint="curve")
    d.arc(box(2, 700, 96, 830), start=130, end=300,
          fill=(240, 244, 248), width=7 * SS)
    d.arc(box(16, 668, 128, 812), start=140, end=290,
          fill=(240, 244, 248), width=7 * SS)
    # body
    d.rounded_rectangle(box(150, 520, 452, 952), 90 * SS, fill=fur,
                        outline=OUTLINE, width=9 * SS)
    d.ellipse(box(196, 640, 408, 930), fill=(246, 205, 138))     # belly
    # hind feet
    d.ellipse(box(158, 908, 292, 984), fill=fur, outline=OUTLINE, width=8 * SS)
    d.ellipse(box(330, 908, 464, 984), fill=fur, outline=OUTLINE, width=8 * SS)
    # front legs up onto the counter, paws flat on the top
    d.line(P(420, 640, 486, 586), fill=fur, width=56 * SS)
    d.line(P(420, 730, 500, 600), fill=fur, width=56 * SS)
    d.ellipse(box(452, 548, 540, 596), fill=fur, outline=OUTLINE, width=7 * SS)
    d.ellipse(box(470, 560, 556, 606), fill=fur, outline=OUTLINE, width=7 * SS)
    # head
    d.ellipse(box(196, 268, 268, 452), fill=fur_dark, outline=OUTLINE,
              width=8 * SS)                                       # left ear
    d.ellipse(box(348, 268, 420, 452), fill=fur_dark, outline=OUTLINE,
              width=8 * SS)                                       # right ear
    d.ellipse(box(178, 218, 438, 478), fill=fur, outline=OUTLINE,
              width=9 * SS)                                       # skull
    d.arc(box(238, 300, 292, 344), start=200, end=340,            # happy eye L
          fill=OUTLINE, width=9 * SS)
    d.arc(box(324, 300, 378, 344), start=200, end=340,            # happy eye R
          fill=OUTLINE, width=9 * SS)
    d.arc(box(232, 268, 296, 300), start=200, end=330,            # brow L
          fill=OUTLINE, width=7 * SS)
    d.arc(box(320, 268, 384, 300), start=210, end=340,            # brow R
          fill=OUTLINE, width=7 * SS)
    d.ellipse(box(228, 372, 388, 470), fill=(246, 205, 138))      # muzzle
    d.ellipse(box(272, 366, 344, 414), fill=(52, 34, 24))         # nose
    d.ellipse(box(288, 374, 316, 388), fill=(120, 100, 88))       # nose shine
    # open grin with the tongue out
    d.pieslice(box(246, 402, 370, 486), start=10, end=170, fill=(122, 44, 38),
               outline=OUTLINE, width=6 * SS)
    d.rounded_rectangle(box(282, 440, 336, 512), 20 * SS, fill=(240, 128, 140),
                        outline=OUTLINE, width=6 * SS)           # tongue
    d.line(P(309, 452, 309, 496), fill=(206, 92, 104), width=5 * SS)
    # collar and a plain round tag (no lettering)
    d.arc(box(196, 420, 420, 540), start=25, end=155, fill=(196, 60, 48),
          width=26 * SS)
    d.ellipse(box(288, 492, 330, 534), fill=(246, 196, 84),
              outline=OUTLINE, width=6 * SS)

    # ---- the raccoon, riding the dog's head ---------------------------
    grey = (148, 152, 160)
    grey_dark = (104, 108, 118)
    # ringed tail: a chain of plump segments curling up behind him
    tail_pts = [(248, 232), (190, 252), (142, 242), (112, 212),
                (110, 176), (128, 146)]
    for i in range(len(tail_pts) - 1, -1, -1):
        x, y = tail_pts[i]
        r = 31 - i * 2
        fill = (226, 228, 232) if i % 2 else grey_dark
        d.ellipse(box(x - r, y - r, x + r, y + r), fill=fill,
                  outline=OUTLINE, width=5 * SS)
    # little feet planted on the dog's skull
    d.ellipse(box(238, 236, 292, 268), fill=grey_dark, outline=OUTLINE,
              width=6 * SS)
    d.ellipse(box(322, 236, 376, 268), fill=grey_dark, outline=OUTLINE,
              width=6 * SS)
    # body, leaning toward the jar
    d.rounded_rectangle(box(232, 128, 392, 258), 52 * SS, fill=grey,
                        outline=OUTLINE, width=8 * SS)
    d.ellipse(box(262, 168, 362, 252), fill=(196, 198, 204))     # pale belly
    # arm raised in triumph, holding a cookie
    d.line(P(382, 168, 452, 108), fill=grey, width=34 * SS)
    d.ellipse(box(434, 84, 478, 128), fill=grey_dark, outline=OUTLINE,
              width=6 * SS)
    draw_cookie(d, 486, 74, 34)
    # long arm reaching down into the jar
    d.line(P(388, 196, 560, 300), fill=grey, width=32 * SS)
    d.line(P(560, 300, 664, 372), fill=grey, width=30 * SS)
    d.ellipse(box(640, 352, 700, 398), fill=grey_dark, outline=OUTLINE,
              width=6 * SS)                                       # paw in the jar
    draw_cookie(d, 700, 420, 30)                                  # its next prize
    # head
    d.polygon([P(258, 96), P(282, 40), P(314, 84)], fill=grey_dark,
              outline=OUTLINE)                                    # ear L
    d.polygon([P(330, 84), P(362, 40), P(386, 96)], fill=grey_dark,
              outline=OUTLINE)                                    # ear R
    d.ellipse(box(240, 62, 404, 196), fill=grey, outline=OUTLINE,
              width=8 * SS)                                       # skull
    d.rounded_rectangle(box(246, 104, 398, 148), 20 * SS,         # bandit mask
                        fill=(40, 38, 44))
    d.ellipse(box(272, 112, 306, 140), fill=(255, 255, 255))     # eye L
    d.ellipse(box(338, 112, 372, 140), fill=(255, 255, 255))     # eye R
    d.ellipse(box(286, 118, 304, 140), fill=(30, 26, 24))        # pupil L
    d.ellipse(box(344, 118, 362, 140), fill=(30, 26, 24))        # pupil R
    d.line(P(268, 106, 308, 104), fill=(30, 26, 24), width=6 * SS)  # sly lids
    d.line(P(336, 104, 376, 106), fill=(30, 26, 24), width=6 * SS)
    # stuffed cheeks and muzzle
    d.ellipse(box(238, 138, 306, 192), fill=(206, 208, 214),
              outline=OUTLINE, width=6 * SS)                      # cheek L
    d.ellipse(box(338, 138, 406, 192), fill=(206, 208, 214),
              outline=OUTLINE, width=6 * SS)                      # cheek R
    d.ellipse(box(282, 140, 362, 188), fill=(226, 228, 232))      # muzzle
    d.ellipse(box(302, 138, 342, 162), fill=(40, 34, 30))         # nose
    d.arc(box(288, 156, 356, 196), start=20, end=160,             # smug grin
          fill=OUTLINE, width=6 * SS)
    d.rectangle(box(330, 168, 356, 186), fill=(222, 164, 92))     # cookie corner
    d.ellipse(box(338, 172, 348, 180), fill=(96, 58, 30))         # chip

    return img.resize((1024, 1024), Image.LANCZOS)


if __name__ == "__main__":
    scene().save("entry.png")
    print("wrote entry.png")
