#!/usr/bin/env python3
"""Generate the 6 x 6 in (152.4 mm) injection-packer reference card.

Outputs (in card/output/):
  card_6in.svg              vector card, 152.4 x 152.4 mm (for print shops)
  card_print_cropmarks.pdf  card at 100 % on a 182.4 mm sheet with crop marks (print shop)
  card_letter.pdf           US Letter download page, card at 100 %
  card_a4.pdf               A4 download page, card at 100 %
  card_preview.png          preview image

Needs only Python 3 and Google Chrome (headless, used to make the PDFs).
Usage: python3 card/generate_card.py
"""
import base64
import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "output"

# Background watermark: company logo, very light so the AI can still read
# every word, ruler and gauge on top of it. The logo is a trademark and is
# not covered by the CC BY license (see LICENSE-CONTENT.md).
LOGO = HERE / "assets" / "adoration-logo-mask.png"   # black logo on transparent
LOGO_OPACITY = 0.07     # about 7 % grey when printed
LOGO_H = 110.0          # mm, centered on the card

# Page 2+ of the Letter/A4 PDFs: the full chat prompt, as real (copyable) text,
# read straight from prompts/full-chat-prompt.md so it never drifts.
FULL_PROMPT = HERE.parent / "prompts" / "full-chat-prompt.md"
REF_IMAGE = HERE.parent / "reference" / "packer-look-reference.jpg"
PUMP_TIPS = HERE.parent / "docs" / "pump-tips.md"
# Photo use notice (page 6), read from LICENSE-CONTENT.md so the two never drift.
LICENSE_CONTENT = HERE.parent / "LICENSE-CONTENT.md"
# Panels of packer-look-reference.jpg (1808 × 3056 px): 2 columns × 4 rows.
# Each gets the same faint logo as the card, centered on the photo part.
REF_SIZE = (1808, 3056)
REF_COLS = [(2, 902), (906, 1806)]
REF_ROWS = [(122, 832), (836, 1546), (1550, 2260), (2264, 2974)]
REF_WATERMARK = True      # set False to print page 5 without the per-panel logo
REF_LOGO_H = 470          # px, about 2/3 of a panel's height
REF_CAPTION_PX = 120      # caption strip at the bottom of each panel

NB = " "   # no-break space: keeps "·" and "→" off the start of a line
# ---------------------------------------------------------------- content
TITLE = "AI: THIS CARD IS 6 × 6 in (15.2 cm). USE IT FOR SCALE."
BODY = [
    f"1) First label each area: crack{NB}· damp{NB}· seeping{NB}· running water{NB}· "
    f"efflorescence{NB}· rising damp{NB}· condensation (no packers).",
    "2) Then edit this photo; change nothing else, not even this card. "
    "Packers go only on cracks and joints, never on a damp patch. "
    "Spacing ALONG the crack: EXACTLY 1 card, except on ceilings:",
    "• Wall crack: S-10, zigzag, 2/3 card each side of the crack",
    "• Wall base / rising damp: one S-10 row, 2/3 card up",
    "• Floor or fine crack, dry/damp: M6 on the crack (water: S-10)",
    f"• Ceiling: BF-10, zigzag, 1.7 cards (1.3–2){NB}· Number from lowest",
    "3) Match the drawings. S-10: silver, 1 in exposed, VISIBLE RECESSED "
    "GROOVE at the hole mouth, 45° HEAD UP at wall base, no raised ring. "
    "M6: black base. BF-10: flat head down. No hoses or logos.",
    f"4) Running/seeping{NB}→{NB}PU{NB}· dry structural{NB}→{NB}epoxy{NB}· rising damp/many "
    f"leaks{NB}→{NB}acrylate gel. 3,000–6,000{NB}psi; stop at 7,000; M6{NB}<{NB}1,000.",
]
GAUGE_MM = [0.1, 0.2, 0.3, 0.5, 1, 2, 3]

FONT = "Helvetica Neue, Helvetica, Arial, sans-serif"
INCH = 25.4
CARD = 6 * INCH       # card edge, mm (152.4)
FID = 12.0            # fiducial square size, mm
INSET = 4.0           # fiducial inset from edge, mm
TEXT_LIMIT = 104.0    # prompt text must end above this y (mm)

# S-10 real dimensions (mm), measured from the product photo (overall 86.9 mm)
S10 = dict(sleeve=36.0, collar=1.5, shaft_in=21.5, hex=22.0, neck=2.0, tip=4.0,
           d_sleeve=12.7, d_shaft=8.0, d_hex=9.0, d_neck=4.5, d_tip=6.0)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def wrap(text, size_mm, width_mm, bold=False):
    """Greedy wrap using an average Helvetica glyph width estimate."""
    avg = (0.50 if bold else 0.47) * size_mm
    max_chars = int(width_mm / avg)
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if len(trial) <= max_chars:
            cur = trial
        else:
            lines.append(cur)
            cur = ("  " if text.startswith("•") else "") + word
    if cur:
        lines.append(cur)
    return lines


def txt(x, y, s, size, weight=800, anchor="start"):
    return (f'<text x="{x:.2f}" y="{y:.2f}" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}" font-family="{FONT}">{esc(s)}</text>')


def hatch(x0, y0, length, horizontal, side, n_step=2.0, sw=0.5):
    """Surface line with short hatching on the concrete side."""
    g = []
    if horizontal:
        g.append(f'<line x1="{x0}" y1="{y0}" x2="{x0+length}" y2="{y0}" stroke="#000" stroke-width="{sw}"/>')
        for i in range(int(length / n_step)):
            xx = x0 + i * n_step
            g.append(f'<line x1="{xx}" y1="{y0}" x2="{xx+1.8}" y2="{y0+side*1.8}" stroke="#000" stroke-width="0.18"/>')
    else:
        g.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0+length}" stroke="#000" stroke-width="{sw}"/>')
        for i in range(int(length / n_step)):
            yy = y0 + i * n_step
            g.append(f'<line x1="{x0}" y1="{yy}" x2="{x0+side*1.8}" y2="{yy+1.8}" stroke="#000" stroke-width="0.18"/>')
    return "\n".join(g)


GROOVE_W = 1.3       # drawn groove width, mm (exaggerated so it prints)
GROOVE_FRAC = 0.5    # groove diameter / hex diameter: clearly smaller


def groove_detail(cx, cy, r):
    """Magnified view of the break-off groove at the hole mouth (horizontal)."""
    cid = f"gd{int(cx*10)}{int(cy*10)}"
    sh, hx, gw = 2.2, 2.6, 1.8                 # half shaft, half hex, groove width
    gd = hx * 2 * GROOVE_FRAC
    st = 'stroke="#000" stroke-width="0.2"'
    wxl = cx - 1.5                             # wall line inside the circle
    g = [f'<clipPath id="{cid}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>',
         f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff"/>',
         f'<g clip-path="url(#{cid})">',
         f'<rect x="{cx-r}" y="{cy-r}" width="{wxl-cx+r}" height="{2*r}" fill="#eee"/>',
         f'<rect x="{cx-r}" y="{cy-sh:.2f}" width="{wxl-cx+r:.2f}" height="{2*sh:.2f}" fill="#e6e6e6" '
         f'{st} stroke-dasharray="0.8,0.6"/>',
         f'<rect x="{wxl:.2f}" y="{cy-gd/2:.2f}" width="{gw:.2f}" height="{gd:.2f}" fill="#444" {st}/>',
         f'<rect x="{wxl+gw:.2f}" y="{cy-hx:.2f}" width="{r*2:.2f}" height="{2*hx:.2f}" fill="#c8c8c8" {st}/>',
         f'<line x1="{wxl}" y1="{cy-r}" x2="{wxl}" y2="{cy+r}" stroke="#000" stroke-width="0.5"/>',
         '</g>',
         f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#000" stroke-width="0.3"/>']
    return "\n".join(g)


def s10_icon(wx, cy, k, tilt=0.0, wall=True):
    """S-10 installed in a wall, side view, scale k. wx = wall surface x.

    Inside the hole (dashed outline, left of the wall): ribbed rubber sleeve and
    the lower half of the steel shaft. The break-off groove sits at the surface.
    Outside: hex body, neck and domed grease-nipple tip, about 28 mm (1.1 in).
    """
    st = 'stroke="#000" stroke-width="0.18"'
    d = {key: v * k for key, v in S10.items()}
    g = [hatch(wx, cy - 9, 18, False, -1)] if wall else []
    g.append(f'<g transform="rotate({-tilt} {wx} {cy})">')
    # inside the hole: shaft and sleeve, drawn dashed
    x = wx - d["shaft_in"]
    g.append(f'<rect x="{x:.2f}" y="{cy-d["d_shaft"]/2:.2f}" width="{d["shaft_in"]:.2f}" '
             f'height="{d["d_shaft"]:.2f}" fill="#e6e6e6" {st} stroke-dasharray="0.8,0.6"/>')
    x -= d["collar"]
    g.append(f'<rect x="{x:.2f}" y="{cy-d["d_sleeve"]/2:.2f}" width="{d["collar"]:.2f}" '
             f'height="{d["d_sleeve"]:.2f}" fill="#e6e6e6" {st} stroke-dasharray="0.8,0.6"/>')
    x -= d["sleeve"]
    g.append(f'<rect x="{x:.2f}" y="{cy-d["d_sleeve"]/2:.2f}" width="{d["sleeve"]:.2f}" '
             f'height="{d["d_sleeve"]:.2f}" fill="#bbb" {st} stroke-dasharray="0.8,0.6"/>')
    for i in range(1, 6):       # sleeve ribs
        rx = x + i * d["sleeve"] / 6
        g.append(f'<line x1="{rx:.2f}" y1="{cy-d["d_sleeve"]/2:.2f}" x2="{rx:.2f}" '
                 f'y2="{cy+d["d_sleeve"]/2:.2f}" stroke="#666" stroke-width="0.15"/>')
    # outside: recessed break-off groove at the hole mouth, then hex body, neck, tip.
    # The groove is cut INTO the steel: drawn narrower than the shaft on both
    # sides and dark (shadow), never as a raised ring.
    gw, gd = GROOVE_W, d["d_hex"] * GROOVE_FRAC
    g.append(f'<rect x="{wx:.2f}" y="{cy-gd/2:.2f}" width="{gw:.2f}" height="{gd:.2f}" '
             f'fill="#444" {st}/>')
    x = wx + gw
    hx = d["hex"] - gw
    g.append(f'<rect x="{x:.2f}" y="{cy-d["d_hex"]/2:.2f}" width="{hx:.2f}" '
             f'height="{d["d_hex"]:.2f}" fill="#c8c8c8" {st}/>')
    g.append(f'<line x1="{x:.2f}" y1="{cy-d["d_hex"]/6:.2f}" x2="{x+hx:.2f}" '
             f'y2="{cy-d["d_hex"]/6:.2f}" stroke="#888" stroke-width="0.15"/>')   # hex flat edge
    x += hx
    g.append(f'<rect x="{x:.2f}" y="{cy-d["d_neck"]/2:.2f}" width="{d["neck"]:.2f}" '
             f'height="{d["d_neck"]:.2f}" fill="#c8c8c8" {st}/>')
    x += d["neck"]
    r = d["d_tip"] / 2
    g.append(f'<path d="M{x:.2f},{cy-r:.2f} h{d["tip"]-r:.2f} a{r:.2f},{r:.2f} 0 0 1 0,{2*r:.2f} '
             f'h{-(d["tip"]-r):.2f} z" fill="#9a9a9a" {st}/>')
    g.append('</g>')
    return "\n".join(g)


def packer_icons():
    """Bottom area: S-10 (wall), M6 (floor), BF-10 (ceiling), as installed."""
    g = []
    # ---- S-10 at the wall base, section view: hole drilled 45° DOWN into the
    # wall toward the wall-floor joint, so the packer leans OUT and UP (head up).
    wx, fy, cy, k = 106.0, 146.0, 128.0, 0.45     # wall line x, floor y, entry y
    g.append(hatch(wx, 106.0, fy - 106.0, False, -1))      # wall surface (concrete left)
    g.append(hatch(wx, fy, 22.0, True, +1))                 # floor surface (concrete below)
    g.append(s10_icon(wx, cy, k, tilt=45.0, wall=False))
    g.append(f'<path d="M{wx+9},{cy} A9,9 0 0 0 {wx+6.36:.2f},{cy-6.36:.2f}" fill="none" '
             f'stroke="#000" stroke-width="0.2"/>')
    g.append(txt(wx + 1.5, 109.5, "S-10", 4.2, 800))
    g.append(txt(wx + 10.5, cy - 1.2, "45° HEAD UP", 2.4, 800))
    g.append(txt(wx - 2, cy - 7, "hole drilled", 2.4, 600, "end"))
    g.append(txt(wx - 2, cy - 4.1, "45° DOWN", 2.4, 800, "end"))
    # arrow to the recessed groove, and its label
    gx_, gy_ = wx + GROOVE_W / 2 * 0.707, cy - GROOVE_W / 2 * 0.707
    g.append(f'<line x1="{wx+4.5}" y1="{cy+5.2}" x2="{gx_+0.9:.2f}" y2="{gy_+1.1:.2f}" '
             f'stroke="#000" stroke-width="0.3"/>')
    g.append(f'<path d="M{gx_+0.3:.2f},{gy_+0.4:.2f} l1.9,0.6 l-1.2,1.4 z" fill="#000"/>')
    g.append(txt(wx + 3, cy + 8.3, "RECESSED GROOVE", 2.4, 800))
    g.append(txt(wx + 3, cy + 11.1, "AT HOLE MOUTH", 2.4, 800))
    g.append(txt(wx + 3, cy + 13.9, "(BREAK-OFF POINT)", 2.4, 700))
    g.append(groove_detail(125.0, 112.5, 6.0))
    g.append(txt(125.0, 121.3, "groove detail", 2.0, 600, "middle"))
    # ---- M6 on a floor, side view along the crack. Base plate true size: 1.8 in (45.7 mm) long
    mx, my = 50.0, 142.0
    st = 'stroke="#000" stroke-width="0.18"'
    g.append(hatch(mx - 26, my, 52, True, +1))
    g.append(f'<line x1="{mx-26}" y1="{my+0.1}" x2="{mx+26}" y2="{my+0.1}" stroke="#777" stroke-width="1.0"/>')  # epoxy paste
    g.append(f'<rect x="{mx-22.85}" y="{my-1.4}" width="45.7" height="1.4" fill="#1e1e1e" {st}/>')   # base plate
    g.append(f'<rect x="{mx-4}" y="{my-10}" width="8" height="8.6" fill="#1e1e1e" {st}/>')     # black body
    g.append(f'<rect x="{mx-1.6}" y="{my-12}" width="3.2" height="2" fill="#c8c8c8" {st}/>')  # hex
    g.append(f'<path d="M{mx-1.4},{my-12} v-1.2 a1.4,1.4 0 0 1 2.8,0 v1.2 z" fill="#9a9a9a" {st}/>')
    g.append(txt(mx - 25, my - 3, "M6", 4.2, 800, "end"))
    g.append(txt(mx + 6, my - 6, "on the crack", 2.4, 600))
    # ---- BF-10 hanging from a ceiling, scale 0.6
    bx, by = 140.0, 107.0
    g.append(hatch(bx - 10, by, 20, True, -1))
    g.append(f'<rect x="{bx-2.4}" y="{by}" width="4.8" height="9" fill="#c8c8c8" {st}/>')
    g.append(f'<rect x="{bx-3.4}" y="{by+9}" width="6.8" height="3" fill="#9a9a9a" {st}/>')
    g.append(f'<rect x="{bx-8}" y="{by+12}" width="16" height="2.8" rx="1" fill="#777" {st}/>')
    g.append(txt(bx, by + 21.5, "BF-10", 4.2, 800, "middle"))
    return "\n".join(g)


# ---------------------------------------------------------------- card svg
def watermark():
    if not LOGO.exists():
        return ""
    w_px, h_px = 869, 972   # adoration-logo-mask.png
    h = LOGO_H
    w = h * w_px / h_px
    data = base64.b64encode(LOGO.read_bytes()).decode()
    return (f'<image x="{(CARD-w)/2:.2f}" y="{(CARD-h)/2:.2f}" width="{w:.2f}" height="{h:.2f}" '
            f'opacity="{LOGO_OPACITY}" href="data:image/png;base64,{data}"/>')


def card_group():
    g = []
    g.append(f'<rect x="0.1" y="0.1" width="{CARD-0.2}" height="{CARD-0.2}" '
             f'fill="#fff" stroke="#000" stroke-width="0.25"/>')
    g.append(watermark())

    # fiducials
    far = CARD - INSET - FID
    for x, y in [(INSET, INSET), (far, INSET), (INSET, far), (far, far)]:
        g.append(f'<rect x="{x}" y="{y}" width="{FID}" height="{FID}" fill="#000"/>')
    g.append(f'<circle cx="{far+FID/2}" cy="{far+FID/2}" r="2.4" fill="#fff"/>')

    # top cm ruler: 0..10 cm
    x0, y0 = 22.0, INSET
    for mm in range(0, 101):
        h = 4.0 if mm % 10 == 0 else (2.8 if mm % 5 == 0 else 1.6)
        g.append(f'<line x1="{x0+mm}" y1="{y0}" x2="{x0+mm}" y2="{y0+h}" '
                 f'stroke="#000" stroke-width="0.18"/>')
        if mm % 10 == 0:
            last = mm == 100
            g.append(txt(x0 + mm + (1.0 if last else 0), y0 + 7.0,
                         f"{mm//10}" + (" cm" if last else ""), 2.6,
                         700 if last else 400, "end" if last else "middle"))
    g.append(f'<line x1="{x0}" y1="{y0}" x2="{x0+100}" y2="{y0}" stroke="#000" stroke-width="0.25"/>')

    # left inch ruler: 0..4 in
    y1, x1 = 20.0, INSET
    for i in range(0, 33):           # eighths
        y = y1 + i * INCH / 8
        h = 4.0 if i % 8 == 0 else (2.8 if i % 4 == 0 else 1.6)
        g.append(f'<line x1="{x1}" y1="{y:.3f}" x2="{x1+h}" y2="{y:.3f}" '
                 f'stroke="#000" stroke-width="0.18"/>')
        if i % 8 == 0:
            g.append(txt(x1 + 5.0, y + 0.9, f"{i//8}", 2.6, 400))
    g.append(f'<line x1="{x1}" y1="{y1}" x2="{x1}" y2="{y1+4*INCH:.3f}" stroke="#000" stroke-width="0.25"/>')
    g.append(txt(x1 + 0.2, y1 + 4 * INCH + 4.0, "in", 2.8, 700))

    # prompt text block
    tx, ty, tw = 16.0, 16.5, 131.0
    size_t, size_b = 4.5, 4.0
    lh_t, lh_b = 5.2, 4.7
    y = ty
    for line in wrap(TITLE, size_t, tw, bold=True):
        y += lh_t
        g.append(f'<text x="{tx}" y="{y:.2f}" font-size="{size_t}" font-weight="800" '
                 f'font-family="{FONT}">{esc(line)}</text>')
    y += 1.2
    for para in BODY:
        for line in wrap(para, size_b, tw, bold=True):
            y += lh_b
            g.append(f'<text x="{tx}" y="{y:.2f}" font-size="{size_b}" font-weight="600" '
                     f'font-family="{FONT}" xml:space="preserve">{esc(line)}</text>')
        y += 0.6
    text_bottom = y

    # crack-width gauge (left of the S-10 drawing)
    gx, gy, gh, step = 20.0, 110.0, 9.0, 8.0
    g.append(txt(gx - 0.5, gy - 1.6, "CRACK WIDTH (mm)", 2.6, 700))
    for i, w in enumerate(GAUGE_MM):
        cx = gx + 1.5 + i * step
        g.append(f'<rect x="{cx - w/2:.3f}" y="{gy}" width="{w}" height="{gh}" fill="#000"/>')
        g.append(txt(cx + max(w / 2, 0.3) + 0.6, gy + gh - 0.5, "%g" % w, 2.6, 400))

    g.append(packer_icons())
    return "\n".join(g), text_bottom


def card_svg(standalone=True, x=0.0, y=0.0):
    body, bottom = card_group()
    if bottom > TEXT_LIMIT:
        sys.exit(f"Prompt text too long: ends at {bottom:.1f} mm, limit {TEXT_LIMIT} mm")
    inner = f'<g transform="translate({x},{y})">\n{body}\n</g>'
    if not standalone:
        return inner
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{CARD}mm" height="{CARD}mm" '
            f'viewBox="0 0 {CARD} {CARD}">\n' + inner + '\n</svg>\n')


# ---------------------------------------------------------------- pages
def crop_marks(x, y, size=CARD, gap=2.0, ln=6.0):
    m = []
    for cx, dx in [(x, -1), (x + size, 1)]:
        for cy, dy in [(y, -1), (y + size, 1)]:
            m.append(f'<line x1="{cx+dx*gap}" y1="{cy}" x2="{cx+dx*(gap+ln)}" y2="{cy}" stroke="#000" stroke-width="0.2"/>')
            m.append(f'<line x1="{cx}" y1="{cy+dy*gap}" x2="{cx}" y2="{cy+dy*(gap+ln)}" stroke="#000" stroke-width="0.2"/>')
    return "\n".join(m)


def page_svg(w_mm, h_mm, name):
    cx = (w_mm - CARD) / 2
    cy = 50.0
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w_mm}mm" height="{h_mm}mm" '
         f'viewBox="0 0 {w_mm} {h_mm}">',
         f'<rect width="{w_mm}" height="{h_mm}" fill="#fff"/>']
    t = lambda x, y, s, txt_, wgt=400, anchor="start": p.append(
        f'<text x="{x}" y="{y}" font-size="{s}" font-weight="{wgt}" text-anchor="{anchor}" '
        f'font-family="{FONT}">{esc(txt_)}</text>')
    mid = w_mm / 2
    t(mid, 15, 6.5, "Injection Packer & Port Layout Card", 800, "middle")
    t(mid, 22.5, 3.8, f"Print at 100 % / “Actual size” on {name} paper. Do NOT use “Fit to page”.", 400, "middle")
    t(mid, 28.5, 3.4, "Check: the bar below must measure exactly 100 mm. If not, fix the print scale and reprint.", 400, "middle")
    bx, by = mid - 50, 32.0
    p.append(f'<rect x="{bx}" y="{by}" width="100" height="2.2" fill="#000"/>')
    for i in range(0, 11):
        p.append(f'<line x1="{bx+i*10}" y1="{by+2.2}" x2="{bx+i*10}" y2="{by+4.4}" stroke="#000" stroke-width="0.25"/>')
    t(bx, by + 8, 2.8, "0", 400, "middle"); t(bx + 100, by + 8, 2.8, "100 mm", 400, "middle")
    p.append(crop_marks(cx, cy))
    p.append(card_svg(standalone=False, x=cx, y=cy))
    steps = [
        "HOW TO USE   (cut along the crop marks: card = 6 × 6 in = 152.4 mm)",
        "1.  Print on removable waterproof sticker paper (or plain paper + painter’s tape). Cut out the card.",
        "     Wipe a spot dry and dust-free 2–6 in (5–15 cm) from the crack.",
        "     Stick it FLAT ON THE SAME WALL as the crack, not on the packer line (wall base: about 8 in up).",
        "2.  Photo from 16–20 in (40–50 cm). The card should fill at least 1/4 of the frame; its text must be sharp.",
        "3.  Optional: step back 3–6 ft (1–2 m) for a second photo showing the whole crack.",
        "4.  Send the photo to an AI chat app that can edit images. It returns the photo with packers placed.",
        "     Best results: paste the full prompt (pages 3–4) and attach the reference image on page 5.",
        "     Pump tips (test run, cleaning, multi-day jobs): page 2.",
        "The AI layout and plan are for reference only, not an engineering design; verify on site. Beams,",
        "columns, load-bearing slabs: have a licensed structural engineer review the plan first. Before use,",
        "read the material supplier’s TDS and SDS and follow them. Wear eye protection and gloves.",
    ]
    y = cy + CARD + 12
    for i, s in enumerate(steps):
        t(20, y, 3.6 if i else 3.9, s, 800 if i == 0 else 400)
        y += 5.6 if i < 9 else 4.8
    p.append("</svg>")
    return "\n".join(p)


def md_to_html(md):
    """Tiny Markdown subset: ## headings, nested '-' lists, **bold**, paragraphs."""
    import html as H
    import re
    out, depth = [], 0
    def close_to(d):
        nonlocal depth
        while depth > d:
            out.append("</ul>")
            depth -= 1
    for ln in md.splitlines():
        if not ln.strip():
            continue
        e = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", H.escape(ln.strip(), quote=False))
        m = re.match(r"^( *)- ", ln)
        if m:
            d = len(m.group(1)) // 2 + 1
            while depth < d:
                out.append("<ul>")
                depth += 1
            close_to(d)
            out.append("<li>" + e[2:] + "</li>")
            continue
        close_to(0)
        if ln.startswith("## "):
            out.append("<h2>" + e[3:] + "</h2>")
        else:
            out.append("<p>" + e + "</p>")
    close_to(0)
    return "\n".join(out)


def tips_page_html():
    if not PUMP_TIPS.exists():
        return ""
    body = PUMP_TIPS.read_text(encoding="utf-8").split("\n---\n", 1)[1]
    return ('<section class="pp tips"><h1>Pump tips: test run, first injection, cleaning</h1>'
            + md_to_html(body) + '</section>')


def prompt_pages_html():
    """Full prompt (pages 3–4), packer look reference (page 5) and photo use notice (page 6)."""
    import html as H
    import re
    md = FULL_PROMPT.read_text(encoding="utf-8")
    body = md.split("\n---\n", 1)[1].strip()
    lines = []
    for ln in body.splitlines():
        e = H.escape(ln, quote=False)
        e = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", e)
        if ln.startswith("#"):
            e = f'<span class="h">{e}</span>'
        lines.append(e)
    out = ['<section class="pp">',
           '<h1>Full prompt (for best results)</h1>',
           '<ol class="how">'
           '<li>Open a <b>new chat</b> in an AI app that can edit images (for example ChatGPT or Gemini).</li>'
           '<li><b>Copy all the text in the box</b>, from “Act as” to the end, and paste it into the chat.</li>'
           '<li>Attach <b>photo 1</b>: your photo with the card. Attach <b>photo 2</b>: the Packer look '
           'reference on page 5 (take a screenshot of that page). Then send.</li>'
           '</ol>',
           '<div class="box">' + "\n".join(lines) + '</div>',
           '</section>']
    if REF_IMAGE.exists():
        import base64 as b64
        data = b64.b64encode(REF_IMAGE.read_bytes()).decode()
        out += ['<section class="pp ref">',
                '<h1>Photo 2: Packer look reference</h1>',
                '<p>Take a screenshot of this image and attach it as photo 2.</p>',
                ref_image_svg(data),
                '<p class="note">Photos are for reading and reference with this project only and are not '
                'under its open licenses; other commercial use requires authorization from the respective '
                'rights holder. Full notice on the next page.<br>'
                '照片仅供配合本项目阅读与参考，不属于开放许可范围；另行商业使用须取得相应权利人授权。完整说明见后页。</p>',
                '</section>']
    out.append(notice_page_html())
    return "\n".join(out)


def ref_image_svg(jpg_b64):
    """The reference collage with the card's faint logo centered on each of its 8 panels."""
    W, H = REF_SIZE
    parts = [f'<svg class="refimg" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">',
             f'<image x="0" y="0" width="{W}" height="{H}" href="data:image/jpeg;base64,{jpg_b64}"/>']
    if REF_WATERMARK and LOGO.exists():
        logo = base64.b64encode(LOGO.read_bytes()).decode()
        lh = REF_LOGO_H
        lw = lh * 869 / 972
        for x0, x1 in REF_COLS:
            for y0, y1 in REF_ROWS:
                cx = (x0 + x1) / 2
                cy = (y0 + y1 - REF_CAPTION_PX) / 2
                parts.append(f'<image x="{cx - lw/2:.0f}" y="{cy - lh/2:.0f}" width="{lw:.0f}" '
                             f'height="{lh:.0f}" opacity="{LOGO_OPACITY}" '
                             f'href="data:image/png;base64,{logo}"/>')
    parts.append('</svg>')
    return "".join(parts)


def notice_page_html():
    """Page 6: the full photo use notice, English and Chinese, from LICENSE-CONTENT.md."""
    import html as H
    import re
    if not LICENSE_CONTENT.exists():
        return ""
    lc = LICENSE_CONTENT.read_text(encoding="utf-8")
    def section(tag):
        m = re.search(rf"<!-- {tag}:start -->\n## [^\n]*\n(.*?)\n<!-- {tag}:end -->", lc, re.S)
        if not m:
            raise SystemExit(f"LICENSE-CONTENT.md: section {tag} not found")
        return "".join(f"<p>{H.escape(p.strip())}</p>" for p in m.group(1).strip().split("\n\n"))
    return ('<section class="pp notice"><h1>Photo use notice</h1>' + section("photo-notice")
            + '<h1 class="zh">图片使用说明</h1>' + section("photo-notice-zh")
            + '<p class="scope">In these PDFs the notice applies to the photo panels on page 5 '
              '(A, B, C, D, E, H). The drawn panels F and G, the card and the text pages are original '
              'content under CC BY 4.0. The Adoration logo is a trademark, all rights reserved. '
              'Details: LICENSE-CONTENT.md.<br>'
              '本 PDF 中，上述说明适用于第 5 页的照片面板（A、B、C、D、E、H）。绘制的面板 F、G、卡片及文字页为原创内容，'
              '适用 CC BY 4.0；Adoration logo 为商标，保留所有权利。详见 LICENSE-CONTENT.md。</p>'
            + '</section>')


def html_wrap(svg, w_mm, h_mm, extra=""):
    css = (f'@page{{size:{w_mm}mm {h_mm}mm;margin:0}}html,body{{margin:0;padding:0}}'
           f'svg{{display:block}}'
           f'.pp{{break-before:page;padding:8mm 14mm;font-family:{FONT};color:#000}}'
           f'.pp h1{{font-size:14pt;margin:0 0 2mm}}'
           f'.how{{font-size:8.5pt;margin:0 0 2mm;padding-left:5mm;line-height:1.3}}'
           f'.box{{white-space:pre-wrap;font-size:6.9pt;line-height:1.17;border:0.3mm solid #000;'
           f'padding:3mm 3.5mm}}'
           f'.box .h{{font-weight:800}}'
           f'.tips h2{{font-size:11pt;margin:4mm 0 1mm}}.tips{{font-size:9.5pt;line-height:1.35}}'
           f'.tips ul{{margin:0 0 1mm;padding-left:5mm}}.tips p{{margin:2mm 0 1mm}}'
           f'.ref p{{font-size:9pt;margin:0 0 3mm}}.ref .refimg{{width:auto;max-width:100%;height:{h_mm-62}mm;display:block;margin:0 auto}}'
           f'.ref p.note{{font-size:7.5pt;line-height:1.3;margin:2mm 0 0;color:#333}}'
           f'.notice{{font-size:10pt;line-height:1.45}}.notice h1.zh{{margin-top:8mm}}.notice p{{margin:0 0 3mm}}'
           f'.notice p.scope{{font-size:8.5pt;color:#333;margin-top:8mm;border-top:0.3mm solid #999;padding-top:3mm}}')
    return (f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head>'
            f'<body>{svg}{extra}</body></html>')


def chrome():
    for c in ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              shutil.which("google-chrome") or "", shutil.which("chromium") or ""]:
        if c and os.path.exists(c):
            return c
    sys.exit("Google Chrome / Chromium not found (needed for PDF output).")


def to_pdf(html_path, pdf_path):
    subprocess.run([chrome(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={pdf_path}", html_path.as_uri()],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "card_6in.svg").write_text(card_svg(), encoding="utf-8")
    m = 15.0
    pw = CARD + 2 * m
    print_svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{pw}mm" height="{pw}mm" '
                 f'viewBox="0 0 {pw} {pw}"><rect width="{pw}" height="{pw}" fill="#fff"/>'
                 + crop_marks(m, m) + card_svg(standalone=False, x=m, y=m) + '</svg>')
    jobs = [("card_print_cropmarks", print_svg, pw, pw),
            ("card_letter", page_svg(215.9, 279.4, "US Letter"), 215.9, 279.4),
            ("card_a4", page_svg(210, 297, "A4"), 210, 297)]
    for name, s, w, h in jobs:
        html = OUT / f"{name}.html"
        extra = (tips_page_html() + prompt_pages_html()) if name != "card_print_cropmarks" else ""
        html.write_text(html_wrap(s, w, h, extra), encoding="utf-8")
        to_pdf(html, OUT / f"{name}.pdf")
        html.unlink()
        print("wrote", OUT / f"{name}.pdf")
    if shutil.which("pdftoppm"):
        dpi = 200
        px = lambda mm: round(mm / INCH * dpi)
        subprocess.run(["pdftoppm", "-r", str(dpi), "-png", "-singlefile",
                        "-x", str(px(m)), "-y", str(px(m)), "-W", str(px(CARD)), "-H", str(px(CARD)),
                        str(OUT / "card_print_cropmarks.pdf"), str(OUT / "card_preview")], check=True)
        print("wrote", OUT / "card_preview.png")


if __name__ == "__main__":
    main()
