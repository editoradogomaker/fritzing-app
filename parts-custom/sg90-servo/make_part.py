#!/usr/bin/env python3
"""SG90 9g micro servo (translucent blue, white horn) with its 3-wire plug.
The servo is drawn in pixels of a crop of the owner's photo (24.7 px = 1 mm), turned 180 degrees so the label reads upright."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from fzpz import FONT, MM_IN, f, svg, pcb, write

PX = 24.7
W, H, TOP = 35.0, 56.0, 8.0  # canvas in mm; TOP = room for the horn
PIN_X = [26.54, 24.0, 21.46]  # GND, VCC, SIG
PIN_Y = 54.5
WIRES = ["#6b3f22", "#d9262c", "#f59a1b"]  # brown, red, orange

def mm(x, y):  # photo crop pixel -> canvas mm
    return (892 - x) / PX, TOP + (865 - y) / PX

def rect(x0, y0, x1, y1, fill, stroke="none", sw=0, rx=0, op=1):  # photo pixels
    return (f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="{rx}" fill="{fill}" fill-opacity="{op}" '
            f'stroke="{stroke}" stroke-width="{sw}"/>')

def circ(x, y, r, fill, stroke="none", sw=0):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'

def gear(x0, y0, x1, y1):  # side view of a spur gear: disc edge with tooth lines
    s = [rect(x0, y0, x1, y1, "#aab6d6", "#7f8ab0", 3, 8)]
    s += [rect(x, y0 + 5, x + 5, y1 - 5, "#dbe2f4") for x in range(x0 + 12, x1 - 10, 16)]
    return "".join(s)

def text(x, y, t, size, fill):  # photo pixels for position, upright text in mm
    u, v = mm(x, y)
    return f'<text x="{f(u)}" y="{f(v)}" font-family="{FONT}" font-size="{size}" font-weight="bold" text-anchor="middle" fill="{fill}">{t}</text>'

def body():
    blue, edge = "#3b3fae", "#1d1f63"
    b = []
    # output boss, second boss and white splined shaft
    b += [rect(488, 690, 570, 795, "#6f76c4", edge, 4, 16), rect(230, 690, 482, 805, "#4a50b4", edge, 4, 18),
          rect(303, 800, 423, 865, "#e9e7df", "#a9a79e", 4, 8)]
    b += [rect(x, 808, x + 5, 860, "#bdbbb2") for x in range(316, 415, 14)]
    # mounting tabs with their slots
    b += [rect(95, 505, 225, 592, "#484cb6", edge, 5, 14), rect(760, 505, 892, 592, "#484cb6", edge, 5, 14),
          rect(95, 535, 135, 562, "#c9cbe8"), rect(852, 535, 892, 562, "#c9cbe8")]
    # case
    b += [rect(218, 98, 785, 695, blue, edge, 6, 10)]
    # gears seen through the lower case
    b += [rect(245, 538, 760, 688, "#2a2e7a"), gear(262, 545, 640, 578), gear(268, 578, 500, 628), gear(440, 596, 632, 672),
          gear(285, 628, 455, 690), gear(235, 700, 478, 748), gear(300, 748, 420, 800)]
    # circuit board seen through the upper case
    b += [rect(322, 172, 650, 202, "#2f8a5b"), rect(372, 140, 520, 172, "#3a3f55")]
    b += [rect(x, 150, x + 9, 182, "#e8e8ee") for x in (385, 415, 445, 475)]
    b += [circ(625, 165, 20, "#c6cad6", "#6b7090", 3)]
    # screw column and its head, plastic highlights
    b += [rect(752, 125, 778, 660, "#9a9fb0", "#50546a", 3, 6), circ(764, 122, 20, "#c9c9c2", "#77776e", 4),
          rect(232, 205, 262, 500, "#8d92dd", op=0.55), rect(722, 215, 740, 500, "#8d92dd", op=0.45),
          rect(230, 108, 740, 128, "#8d92dd", op=0.45)]
    b += [rect(95, 505, 892, 535, "#8d92dd", op=0.3)]
    # black label with gold rules
    b += [rect(283, 200, 712, 532, "#15130f", "#000", 3), rect(303, 230, 690, 498, "none", "#a98b2c", 4),
          rect(318, 295, 680, 395, "#b3921f"), rect(303, 290, 690, 294, "#a98b2c"), rect(303, 396, 690, 400, "#a98b2c")]
    return b

def breadboard():
    k = 1 / PX
    s = ['<g id="breadboard">']
    # wires first so the case covers their start
    ex, ey = mm(300, 190)
    for i, (color, x) in enumerate(zip(WIRES, PIN_X)):
        y, out = ey - 1.1 + i * 1.1, 32.0 - 1.4 * i
        s.append(f'<path d="M{f(ex)} {f(y)} H{f(out-2.4)} Q{f(out)} {f(y)} {f(out)} {f(y+2.4)} V40.5 C{f(out)} 44 {f(x)} 43 {f(x)} 47" '
                 f'fill="none" stroke="{color}" stroke-width="1.05"/>')
    s += [f'<g transform="translate({f(892*k)} {f(TOP+865*k)}) scale({k:.6f}) rotate(180)">', *body(), '</g>']
    s += [text(500, 355, "Micro Servo", 2.0, "#15130f"), text(500, 318, "9g", 1.8, "#15130f"), text(500, 248, "SG90", 2.2, "#d4b23c")]
    # white single-arm horn on the shaft
    cx = (892 - 363) / PX
    cy = TOP - 0.6
    (tx, ty), r1, r2 = (cx - 8.4, cy - 5.3), 2.3, 1.5
    a, spread = math.atan2(ty - cy, tx - cx), math.acos((r1 - r2) / math.hypot(tx - cx, ty - cy))
    def at(x, y, r, ang):
        return f"{f(x + r * math.cos(ang))} {f(y + r * math.sin(ang))}"
    s += [f'<path d="M{at(cx, cy, r1, a + spread)} A{r1} {r1} 0 1 1 {at(cx, cy, r1, a - spread)} '
          f'L{at(tx, ty, r2, a - spread)} A{r2} {r2} 0 0 1 {at(tx, ty, r2, a + spread)} Z" fill="#f4f3ee" stroke="#9b9a92" stroke-width="0.3"/>',
          f'<circle cx="{f(cx)}" cy="{f(cy)}" r="1.6" fill="#c9c8c0" stroke="#8a897f" stroke-width="0.25"/>',
          f'<path d="M{f(cx-0.9)} {f(cy)} H{f(cx+0.9)} M{f(cx)} {f(cy-0.9)} V{f(cy+0.9)}" stroke="#6f6e66" stroke-width="0.35" fill="none"/>']
    s += [f'<circle cx="{f(cx-t*8.4)}" cy="{f(cy-t*5.3)}" r="0.4" fill="#8a897f"/>' for t in (0.55, 0.75, 0.95)]
    # 3-pin plug
    for x in PIN_X:
        s.append(f'<rect x="{f(x-0.32)}" y="51" width="0.64" height="5" fill="#b8bcc0" stroke="#80858a" stroke-width="0.12"/>')
    s.append(f'<rect x="{f(PIN_X[2]-1.27)}" y="46" width="7.62" height="6.2" rx="0.4" fill="#161616" stroke="#000" stroke-width="0.15"/>')
    s += [f'<rect x="{f(x-0.8)}" y="48.4" width="1.6" height="2.4" fill="#2e2e2e"/>' for x in PIN_X]
    s += [f'<rect id="connector{i}pin" x="{f(x-0.9)}" y="{f(PIN_Y-1)}" width="1.8" height="2" fill="none" stroke="none"/>' for i, x in enumerate(PIN_X)]
    s.append('</g>')
    return svg(W / MM_IN, H / MM_IN, f"0 0 {f(W)} {f(H)}", s)

def schematic():
    s = ['<g id="schematic">', '<rect x="30" y="10" width="80" height="60" fill="#fff" stroke="#000" stroke-width="1"/>',
         f'<text x="85" y="38" font-family="{FONT}" font-size="9" text-anchor="middle" fill="#000">SG90</text>',
         f'<text x="85" y="49" font-family="{FONT}" font-size="5.5" text-anchor="middle" fill="#000">servo 9g</text>']
    for i, (n, y) in enumerate((("GND", 60), ("VCC", 40), ("SIG", 20))):
        s += [f'<line id="connector{i}pin" x1="10" y1="{y}" x2="30" y2="{y}" stroke="#000" stroke-width="1"/>',
              f'<rect id="connector{i}terminal" x="9.5" y="{y-0.5}" width="1" height="1" fill="none" stroke="none"/>',
              f'<text x="34" y="{y+2.3}" font-family="{FONT}" font-size="6.5" fill="#000">{n}</text>']
    s.append('</g>')
    return svg(1.2, 0.8, "0 0 120 80", s)

if __name__ == "__main__":
    assert all(abs((a - b) - 2.54) < 1e-9 for a, b in zip(PIN_X, PIN_X[1:]))
    write(HERE, "SG90_Servo", "SG90_Micro_Servo_9g_01", "SG90 Micro Servo 9g", "M",
          ["servo", "SG90", "micro servo", "servomotor", "motor"],
          "TowerPro-style SG90 9 g micro servo, 4.8-6 V. Wires: brown = GND, red = VCC, orange = PWM signal. Some vendors use other colours.",
          [("GND", "Ground (brown wire)", "male"), ("VCC", "Supply 4.8-6 V (red wire)", "male"), ("SIG", "PWM signal (orange wire)", "male")],
          (breadboard(), schematic(), pcb(10, 6, [(2.46, 3), (5, 3), (7.54, 3)], [])))
