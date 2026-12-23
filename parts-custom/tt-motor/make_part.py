#!/usr/bin/env python3
"""Yellow TT DC gear motor (dual shaft), top view. Proportions measured from photos, in mm."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from fzpz import FONT, MM_IN, K, f, svg, pcb, write

CX = 20          # gearbox centre
AX = 18.65       # neck / motor axis: the neck is flush with the gearbox's left edge
TERMS = [(AX - 11.4, 72.0), (AX + 11.4, 72.0)]  # M+, M-

def breadboard():
    def box(x, y, w, h, fill, stroke="none", sw=0, rx=0):
        return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
    s = ['<g id="breadboard">']
    # white double shaft (flat ends), behind the gearbox
    for x in (0.15, 30.85):
        s += [box(x, 15.65, 9, 6.1, "#ecebe4", "#b9b7ad", 0.25, 0.8), box(x, 16.9, 9, 1.1, "#f8f8f4"), box(x, 20, 9, 1.0, "#d6d4ca")]
    # locating tab on top
    s.append(box(16.4, 0.5, 3, 4.2, "#f0cd3a", "#b99a1e", 0.25, 0.4))
    # upper gearbox
    s += [box(CX - 11.25, 3.9, 22.5, 41.8, "#f4d441", "#b99a1e", 0.35, 1.2),
          box(CX - 10.9, 4.4, 1.8, 40.8, "#f7dc5c", rx=0.8), box(CX + 9.2, 4.4, 1.7, 40.8, "#e6c535", rx=0.8)]
    # small yellow nub and rounded screw head on the right side
    s += [box(CX + 11.25, 29.4, 0.9, 3, "#e3c134"),
          box(CX + 11.25, 39.7, 1.9, 3.6, "#b9bcc0", "#777", 0.2, 0.9), box(CX + 12.0, 39.9, 0.25, 3.2, "#85888c"), box(CX + 12.55, 40.1, 0.25, 2.8, "#85888c")]
    # neck (lower gearbox step), flush left
    s += [box(CX - 11.25, 45.7, 19.8, 13.3, "#f0cf3c", "#b99a1e", 0.35, 0.6), box(CX - 11.05, 45.7, 19.4, 1.0, "#c9a826"),
          box(CX - 10.8, 46.8, 1.7, 11.9, "#f4d853"), box(AX + 7.6, 46.8, 1.7, 11.9, "#e2c033")]
    # metal motor can
    s += [box(AX - 9.25, 59, 18.5, 10, "#b7babd", "#75787b", 0.3, 0.8), box(AX - 7.2, 59.2, 4.2, 9.6, "#c6c9cc"),
          box(AX + 5, 59.2, 3.6, 9.6, "#a6a9ac")]
    # black end cap with its two short prongs and a faint rib
    s += [box(AX - 2.45, 66.6, 1.2, 3, "#262626", rx=0.5), box(AX + 1.25, 66.6, 1.2, 3, "#262626", rx=0.5),
          f'<path d="M{f(AX-9.5)} 68.9 H{f(AX+9.5)} V71.5 Q{f(AX+9.5)} 75 {f(AX+5.5)} 75 H{f(AX-5.5)} Q{f(AX-9.5)} 75 {f(AX-9.5)} 71.5 Z" fill="#262626" stroke="#000" stroke-width="0.3"/>',
          box(AX - 0.4, 69.6, 0.8, 5, "#383838", rx=0.4)]
    # clear U-shaped retaining strap, from the yellow side ears around the cap
    s += [box(AX - 12, 50.4, 2, 2.6, "#f0cf3c", "#b99a1e", 0.2, 0.3), box(AX + 10, 50.4, 2, 2.6, "#f0cf3c", "#b99a1e", 0.2, 0.3),
          f'<path d="M{f(AX-11)} 51.4 H{f(AX-8.7)} V72 Q{f(AX-8.7)} 74.2 {f(AX-6)} 74.2 H{f(AX+6)} Q{f(AX+8.7)} 74.2 {f(AX+8.7)} 72 V51.4 H{f(AX+11)} V72.5 Q{f(AX+11)} 76.5 {f(AX+6.5)} 76.5 H{f(AX-6.5)} Q{f(AX-11)} 76.5 {f(AX-11)} 72.5 Z" fill="#e3dcc0" fill-opacity="0.7" stroke="#b3ac92" stroke-width="0.2"/>']
    # tinned solder lugs, red/black paint marks for polarity
    for (x, y), mark in zip(TERMS, ("#d22", "#111")):
        s += [box(x - 1.7, y - 1.3, 3.4, 2.6, "#c3c6c9", "#777b7f", 0.25, 0.8), f'<circle cx="{f(x)}" cy="{f(y)}" r="0.7" fill="{mark}"/>']
    s += [f'<rect id="connector{i}pin" x="{f(x-1.6)}" y="{f(y-1.6)}" width="3.2" height="3.2" fill="none" stroke="none"/>' for i, (x, y) in enumerate(TERMS)]
    s.append('</g>')
    return svg(40 / MM_IN, 77 / MM_IN, "0 0 40 77", s)

def schematic():
    s = ['<g id="schematic">', '<circle cx="50" cy="30" r="20" fill="#fff" stroke="#000" stroke-width="1.4"/>',
         f'<text x="50" y="36" font-family="{FONT}" font-size="18" text-anchor="middle" fill="#000">M</text>',
         f'<text x="18" y="26" font-family="{FONT}" font-size="7" text-anchor="middle" fill="#000">+</text>',
         f'<text x="82" y="26" font-family="{FONT}" font-size="7" text-anchor="middle" fill="#000">-</text>']
    for i, (x1, x2) in enumerate(((10, 30), (90, 70))):
        s += [f'<line id="connector{i}pin" x1="{x1}" y1="30" x2="{x2}" y2="30" stroke="#000" stroke-width="1"/>',
              f'<rect id="connector{i}terminal" x="{x1-0.5}" y="29.5" width="1" height="1" fill="none" stroke="none"/>']
    s.append('</g>')
    return svg(1.0, 0.6, "0 0 100 60", s)

if __name__ == "__main__":
    silk = [f'<text x="{f(5*K)}" y="{f(4.5*K)}" font-family="{FONT}" font-size="80" text-anchor="middle" fill="#fff">M</text>']
    write(HERE, "TT_Motor", "TT_DC_Gear_Motor_01", "DC Gear Motor (TT, yellow, dual shaft)", "M",
          ["DC motor", "TT motor", "gear motor", "motor DC", "robot"],
          "Yellow TT DC gear motor, 1:48, dual output shaft, 3-6 V. Connect M+ and M- to one output pair of a motor driver; swapping them reverses the direction.",
          [("M+", "Motor terminal (red wire)", "female"), ("M-", "Motor terminal (black wire)", "female")],
          (breadboard(), schematic(), pcb(10, 6, [(2.5, 3), (7.5, 3)], silk)))
