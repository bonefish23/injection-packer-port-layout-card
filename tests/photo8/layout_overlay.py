#!/usr/bin/env python3
"""Photo 8 test: use the reference card as a homography to place packers by the project rules.

The card corners in the image define a mapping between wall millimetres and image pixels.
Every layout point is chosen in wall mm, then projected into the photo.
Usage: python3 layout_overlay.py <photo_with_card.jpg> <out.png>
"""
import json
import math
import subprocess
import sys

# Card corners in the 1600 px composite (TL, TR, BR, BL) <-> card mm.
# The card is 6 x 6 in (152.4 mm) since v0.6. The IMG corners below were measured on
# the old test composite: re-measure them on your own photo before running.
CARD = 152.4
IMG = [(960, 288), (1100, 410), (1100, 640), (960, 517)]
MM = [(0, 0), (CARD, 0), (CARD, CARD), (0, CARD)]


def solve(a, b):
    n = len(b)
    m = [row[:] + [b[i]] for i, row in enumerate(a)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(m[r][c]))
        m[c], m[p] = m[p], m[c]
        for r in range(n):
            if r != c:
                f = m[r][c] / m[c][c]
                m[r] = [x - f * y for x, y in zip(m[r], m[c])]
    return [m[i][n] / m[i][i] for i in range(n)]


def homography(src, dst):
    a, b = [], []
    for (x, y), (u, v) in zip(src, dst):
        a.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); b.append(u)
        a.append([0, 0, 0, x, y, 1, -v * x, -v * y]); b.append(v)
    h = solve(a, b) + [1.0]
    return [h[0:3], h[3:6], h[6:9]]


def apply(h, p):
    x, y = p
    w = h[2][0] * x + h[2][1] * y + h[2][2]
    return ((h[0][0] * x + h[0][1] * y + h[0][2]) / w,
            (h[1][0] * x + h[1][1] * y + h[1][2]) / w)


H = homography(MM, IMG)      # wall mm -> image px
Hi = homography(IMG, MM)     # image px -> wall mm

# ---- scene reading (what the AI is asked to do), image px
EXISTING = {  # visible packer entry points along the wall-base row, near to far
    "E1": (1300, 835), "E2": (950, 505), "E3": (760, 335),
    "E4": (640, 235), "E5": (560, 165), "E6": (465, 80),
}
JOINT_IMG = [(1150, 300), (1158, 600)]   # dark vertical band (joint / damp crack), centre line

report = {"existing_spacing_mm": {}, "proposed": []}
ex_mm = {k: Hi_p for k, Hi_p in ((k, apply(Hi, v)) for k, v in EXISTING.items())}
keys = list(EXISTING)
for a, b in zip(keys, keys[1:]):
    (u1, v1), (u2, v2) = ex_mm[a], ex_mm[b]
    report["existing_spacing_mm"][f"{a}-{b}"] = round(math.hypot(u2 - u1, v2 - v1))

# ---- layout by project rules, in wall mm
SPACING, OFFSET = 152.4, 101.6   # 6 in = 1 card along the crack; 4 in = 2/3 card off the crack
ju = sum(apply(Hi, p)[0] for p in JOINT_IMG) / len(JOINT_IMG)        # joint u (vertical line on wall)
row_v = ex_mm["E1"][1]                                               # wall-base row height (v)
proposed = []
v = row_v - SPACING                                                  # lowest packer one step above the base row
n = 1
while True:
    side = -1 if n % 2 else 1
    pt = apply(H, (ju + side * OFFSET, v))
    if pt[1] < 15:
        break
    if 0 <= pt[0] <= 1600:
        proposed.append((n, pt, (ju + side * OFFSET, v)))
    v -= SPACING
    n += 1

# infill on the base row where the gap is wider than 6 in (between E1 and E2 only, in focus)
(u1, v1), (u2, v2) = ex_mm["E1"], ex_mm["E2"]
gap = math.hypot(u2 - u1, v2 - v1)
k = math.ceil(gap / SPACING)
infill = [apply(H, (u1 + (u2 - u1) * i / k, v1 + (v2 - v1) * i / k)) for i in range(1, k)]

# ---- draw
draw = []
jtop, jbot = apply(H, (ju, row_v - 5 * SPACING)), apply(H, (ju, row_v))
draw += ["-stroke", "#ffcc00", "-strokewidth", "3", "-fill", "none",
         "-draw", f"stroke-dasharray 14 8 line {jtop[0]:.0f},{jtop[1]:.0f} {jbot[0]:.0f},{jbot[1]:.0f}"]
for name, (x, y) in EXISTING.items():
    draw += ["-stroke", "#00d0ff", "-strokewidth", "3", "-fill", "none",
             "-draw", f"circle {x},{y} {x+14},{y}",
             "-stroke", "none", "-fill", "#00d0ff", "-pointsize", "22",
             "-draw", f"text {x+16},{y-12} '{name}'"]
for i, (x, y) in enumerate(infill, 1):
    draw += ["-stroke", "#ff5a00", "-strokewidth", "3", "-fill", "#ffffff80",
             "-draw", f"circle {x:.0f},{y:.0f} {x+11:.0f},{y:.0f}",
             "-stroke", "none", "-fill", "#ff5a00", "-pointsize", "22",
             "-draw", f"text {x+14:.0f},{y+28:.0f} 'A{i}'"]
for n, (x, y), _ in proposed:
    draw += ["-stroke", "#ff5a00", "-strokewidth", "4", "-fill", "#ff5a00",
             "-draw", f"circle {x:.0f},{y:.0f} {x+12:.0f},{y:.0f}",
             "-stroke", "none", "-fill", "#ffffff", "-pointsize", "18",
             "-draw", f"text {x-5:.0f},{y+6:.0f} '{n}'"]
legend = ["S-10 layout test (photo 8, synthetic card)",
          "Orange 1,2,3 = proposed, alternating 2/3 card (4 in) off the joint,",
          "   6 in apart; numbers = injection order (from lowest)",
          "Orange A = proposed infill on wall-base row (gap > 6 in)",
          "Blue E = existing packers in photo",
          "Proposed layout - verify on site"]
draw += ["-stroke", "none", "-fill", "#000000b0", "-draw", "rectangle 20,610 700,880",
         "-fill", "#ffffff", "-pointsize", "22"]
for i, line in enumerate(legend):
    draw += ["-draw", f"text 36,{648 + i*40} '{line}'"]

subprocess.run(["magick", sys.argv[1], "-font", "/System/Library/Fonts/Helvetica.ttc"] + draw + [sys.argv[2]], check=True)

report["joint_u_mm"] = round(ju)
report["proposed"] = [{"n": n, "wall_mm": [round(a), round(b)], "img_px": [round(x), round(y)]}
                      for n, (x, y), (a, b) in proposed]
report["infill_E1_E2"] = [[round(x), round(y)] for x, y in infill]
print(json.dumps(report, indent=1))
