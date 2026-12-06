#!/usr/bin/env python3
"""Ceiling / BF-10 test.

A) photo 7  -> survey annotation (surfaces, existing packers, BF-10 candidate zone)
B) W1 (slab underside with a damp crack) -> BF-10 layout from a synthetic card homography

Usage: python3 run_ceiling_test.py <photo7.jpg> <w1.jpg> <card_png> <out_dir>
"""
import json
import math
import subprocess
import sys

FONT = "/System/Library/Fonts/Helvetica.ttc"


# ---------------------------------------------------------------- homography helpers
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
    return ((h[0][0] * x + h[0][1] * y + h[0][2]) / w, (h[1][0] * x + h[1][1] * y + h[1][2]) / w)


def text(x, y, s, color="#ffffff", size=20):
    s = s.replace("'", "")
    return ["-stroke", "none", "-fill", color, "-pointsize", str(size), "-draw", f"text {x:.0f},{y:.0f} '{s}'"]


def label_box(x, y, s, color, size=19):
    w = int(len(s) * size * 0.52) + 12
    return ["-stroke", "none", "-fill", "#000000a0", "-draw",
            f"rectangle {x-4:.0f},{y-size:.0f} {x+w:.0f},{y+6:.0f}"] + text(x, y, s, color, size)


def run(img, draw, out):
    subprocess.run(["magick", img, "-font", FONT] + draw + [out], check=True)


# ---------------------------------------------------------------- A) photo 7 survey
def photo7(src, out):
    d = []
    existing = [(485, 102), (475, 142), (620, 150), (675, 225), (455, 300), (630, 330), (737, 382)]
    # foam band (vertical face) and overhead candidate line
    d += ["-stroke", "#ffe600", "-strokewidth", "3", "-fill", "none",
          "-draw", "stroke-dasharray 10 7 polyline 503,85 495,300 478,520 465,700"]
    d += ["-stroke", "#ff5a00", "-strokewidth", "5", "-fill", "none",
          "-draw", "stroke-dasharray 12 6 polyline 690,402 740,392 800,388 845,378"]
    for i, (x, y) in enumerate(existing, 1):
        d += ["-stroke", "#00d0ff", "-strokewidth", "3", "-fill", "none",
              "-draw", f"circle {x},{y} {x+11},{y}"] + text(x + 13, y - 8, f"E{i}", "#00d0ff", 18)
    d += ["-stroke", "#ff3b3b", "-strokewidth", "3", "-fill", "none", "-draw", "circle 668,478 700,478"]
    d += label_box(40, 60, "S4 slab underside (overhead)", "#ffffff")
    d += label_box(250, 560, "S1 column face (vertical) -> S-10", "#ffffff")
    d += label_box(860, 120, "S2 beam/wall side face (vertical, damp) -> S-10", "#ffffff")
    d += label_box(860, 260, "S3 beam soffit edge (overhead) -> BF-10 zone", "#ff9a5a")
    d += label_box(860, 290, "   foam beads = leak line; seen edge-on:", "#ff9a5a")
    d += label_box(860, 320, "   need photo from below + card", "#ff9a5a")
    d += label_box(20, 650, "Yellow: PU foam band - crack beneath unconfirmed", "#ffe600")
    d += label_box(20, 685, "Red circle: coupler held by hand (BF-10 removes this)", "#ff6b6b")
    d += label_box(20, 615, "Blue E1-E7: existing packers (both sides of band)", "#00d0ff")
    run(src, d, out)


# ---------------------------------------------------------------- B) W1 BF-10 layout
W1_CARD_IMG = [(250, 425), (372, 400), (380, 478), (256, 512)]   # synthetic card on the soffit
# The card is 6 x 6 in (152.4 mm) since v0.6. W1_CARD_IMG was placed for the old
# 10 cm card: re-place it on your own photo before running.
CARD = 152.4
CARD_MM = [(0, 0), (CARD, 0), (CARD, CARD), (0, CARD)]
W1_CRACK = [(0, 140), (250, 250), (465, 335), (695, 410), (915, 470), (1200, 570)]  # damp band centre
W1_EXISTING = [(95, 150), (465, 370), (695, 445), (915, 485), (1045, 555), (1135, 605)]
W1_WALL_EDGE = [(0, 800), (1200, 640)]   # wall-ceiling edge; nothing below it belongs to the soffit
SPACING, OFFSET, EXACT_R = 254.0, 101.6, 304.8   # overhead default 10 in (R17); 4 in off; exact within 2 cards (12 in, R16)


def below_edge(p):
    (x1, y1), (x2, y2) = W1_WALL_EDGE
    return p[1] > y1 + (y2 - y1) * (p[0] - x1) / (x2 - x1) - 10


def w1(src, card_png, out_card, out_layout):
    W = int(subprocess.check_output(["magick", "identify", "-format", "%w", card_png]))
    q = " ".join(f"{a},{b} {c},{d}" for (a, b), (c, d) in zip([(0, 0), (W, 0), (W, W), (0, W)], W1_CARD_IMG))
    subprocess.run(["magick", src, "(", card_png, "-alpha", "set", "-virtual-pixel", "transparent",
                    "+distort", "Perspective", q, "-blur", "0x0.5", "-modulate", "85", ")",
                    "-background", "none", "-layers", "flatten", out_card], check=True)
    H, Hi = homography(CARD_MM, W1_CARD_IMG), homography(W1_CARD_IMG, CARD_MM)
    crack_mm = [apply(Hi, p) for p in W1_CRACK]
    card_c = (CARD / 2, CARD / 2)

    # walk the crack polyline in ceiling mm, every SPACING mm, alternate sides
    pts, acc, n = [], 0.0, 0
    target = 0.0
    for (a, b) in zip(crack_mm, crack_mm[1:]):
        seg = math.dist(a, b)
        tx, ty = (b[0] - a[0]) / seg, (b[1] - a[1]) / seg
        nx, ny = -ty, tx
        while target <= acc + seg:
            t = target - acc
            base = (a[0] + tx * t, a[1] + ty * t)
            side = -1 if n % 2 == 0 else 1
            mm = (base[0] + side * OFFSET * nx, base[1] + side * OFFSET * ny)
            px = apply(H, mm)
            n += 1
            target += SPACING
            if 0 <= px[0] <= 1200 and 0 <= px[1] <= 1200 and not below_edge(px):
                pts.append({"mm": mm, "px": px, "exact": math.dist(mm, card_c) <= EXACT_R})
        acc += seg

    for i, p in enumerate(pts, 1):
        p["n"] = i
    d = ["-stroke", "#ffe600", "-strokewidth", "3", "-fill", "none",
         "-draw", "stroke-dasharray 12 8 polyline " + " ".join(f"{x},{y}" for x, y in W1_CRACK)]
    for i, (x, y) in enumerate(W1_EXISTING, 1):
        d += ["-stroke", "#00d0ff", "-strokewidth", "3", "-fill", "none",
              "-draw", f"circle {x},{y} {x+10},{y}"] + text(x - 34, y - 6, f"E{i}", "#00d0ff", 18)
    for p in pts:
        x, y = p["px"]
        fill = "#ff5a00" if p["exact"] else "none"
        d += ["-stroke", "#ff5a00", "-strokewidth", "4", "-fill", fill,
              "-draw", f"circle {x:.0f},{y:.0f} {x+13:.0f},{y:.0f}"]
        d += text(x - 6 if p["n"] < 10 else x - 11, y + 7, str(p["n"]), "#ffffff" if p["exact"] else "#ff5a00", 19)
    legend = ["BF-10 layout test (slab underside, synthetic card)",
              "Orange 1..n = proposed BF-10, 10 in apart (overhead), alternating 4 in (2/3 card) off",
              "   numbers = injection order (from one end)",
              "Filled = within 2 cards (12 in) of card (measured)   Hollow = approximate",
              "Blue E = existing packers   Yellow = damp crack line",
              "Proposed layout - verify on site"]
    d += ["-stroke", "none", "-fill", "#000000b8", "-draw", "rectangle 20,900 900,1150"]
    for i, s in enumerate(legend):
        d += text(36, 936 + i * 38, s, "#ffffff", 22)
    run(out_card, d, out_layout)

    ex = [apply(Hi, p) for p in W1_EXISTING]
    return {"proposed": [{"n": p["n"], "ceiling_mm": [round(v) for v in p["mm"]],
                          "img_px": [round(v) for v in p["px"]], "exact": p["exact"]} for p in pts],
            "existing_spacing_mm": [round(math.dist(a, b)) for a, b in zip(ex, ex[1:])]}


if __name__ == "__main__":
    p7, w1img, card, out = sys.argv[1:5]
    photo7(p7, f"{out}/7_survey.png")
    print(json.dumps(w1(w1img, card, f"{out}/w1_with_card.jpg", f"{out}/w1_bf10_layout.png"), indent=1))
