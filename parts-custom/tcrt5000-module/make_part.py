#!/usr/bin/env python3
"""TCRT5000 line-tracking module (blue board, 32 x 14 mm), component side, header pointing down.
Coordinates in the drawing are pixels of the labelled book photo (header on the right), so they can be checked against it."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from fzpz import FONT, MM_IN, f, svg, pcb, write

CJK = "Droid Sans Fallback, Microsoft YaHei, sans-serif"
PIN_X = [10.81, 8.27, 5.73, 3.19]  # VCC, GND, D0, A0 (2.54 mm pitch, A0 leftmost)
PIN_Y = 37.0
NAMES = ["VCC", "GND", "D0", "A0"]

def uv(x, y):  # photo pixel -> board mm (board is tilted 2.1 degrees in the photo)
    return ((x - 345) + (y - 487) * 0.0374) / 29, (-(x - 345) * 0.0374 + (y - 487)) / 29

def rect(x0, y0, x1, y1, fill, stroke="none", sw=0, rx=0):
    u, v = uv((x0 + x1) / 2, (y0 + y1) / 2)
    w, h = (x1 - x0) / 29, (y1 - y0) / 29
    return f'<rect x="{f(u-w/2)}" y="{f(v-h/2)}" width="{f(w)}" height="{f(h)}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'

def circ(x, y, r, fill, stroke="none", sw=0):
    u, v = uv(x, y)
    return f'<circle cx="{f(u)}" cy="{f(v)}" r="{f(r/29)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'

def text(x, y, t, size, rot=0, font=FONT):
    u, v = uv(x, y)
    return (f'<text transform="translate({f(u)} {f(v)}) rotate({rot})" y="{f(size*0.36)}" font-family="{font}" font-size="{size}" '
            f'font-weight="bold" text-anchor="middle" fill="#f2f2f2">{t}</text>')

def outline(x0, y0, x1, y1):
    return rect(x0, y0, x1, y1, "none", "#e8e8e8", 0.18, 0.4)

def chip(x0, y0, x1, y1, body, label=""):  # SMD resistor / capacitor with tin ends, horizontal
    cap = (x1 - x0) * 0.2
    s = [outline(x0 - 7, y0 - 8, x1 + 7, y1 + 8), rect(x0, y0, x1, y1, "#cfd2d4"), rect(x0 + cap, y0, x1 - cap, y1, body)]
    if label:
        s.append(text((x0 + x1) / 2, (y0 + y1) / 2, label, 1.05))
    return "".join(s)

def chip_v(x0, y0, x1, y1, label):  # same, vertical
    cap = (y1 - y0) * 0.2
    return "".join([outline(x0 - 8, y0 - 7, x1 + 8, y1 + 7), rect(x0, y0, x1, y1, "#cfd2d4"), rect(x0, y0 + cap, x1, y1 - cap, "#1a1a1a"),
                    text((x0 + x1) / 2, (y0 + y1) / 2, label, 1.05, -90)])

def breadboard():
    hu, hv = uv(1060, 722)
    hole = f"M{f(hu+1.9)} {f(hv)} a1.9 1.9 0 1 0 -3.8 0 a1.9 1.9 0 1 0 3.8 0 Z"
    b = [f'<path fill-rule="evenodd" d="M0.6 0 H31.4 Q32 0 32 0.6 V13.4 Q32 14 31.4 14 H0.6 Q0 14 0 13.4 V0.6 Q0 0 0.6 0 Z {hole}" fill="#1c4f86" stroke="#0d2c4f" stroke-width="0.2"/>']
    # solder joints of the TCRT5000 mounted on the other face
    b += [outline(375, 495, 515, 655), outline(380, 722, 515, 882)]
    for x, y, tin in ((405, 535, 1), (475, 540, 0), (405, 610, 1), (475, 612, 1), (412, 686, 1),
                      (412, 755, 1), (478, 766, 1), (416, 830, 0), (482, 840, 0)):
        b.append(circ(x, y, 21, "#c9cdd0", "#7f8a90", 0.15))
        b.append(circ(x, y, 9, "#8b9094" if tin else "#f4f4f4"))
    # passives left of the potentiometer
    b += [chip(535, 525, 648, 567, "#9a7a5c"), chip(535, 605, 648, 647, "#9a7a5c"), chip(535, 678, 648, 718, "#1a1a1a", "103"),
          chip(535, 752, 648, 792, "#1a1a1a", "102"), chip(535, 828, 648, 870, "#1a1a1a", "151")]
    # blue trimpot
    b += [rect(662, 485, 893, 730, "#1f63d6", "#103a85", 0.2, 0.3), circ(782, 602, 52, "#2b72e8", "#103a85", 0.2),
          circ(782, 602, 34, "#c2c5c8", "#6c7074", 0.15), rect(756, 596, 808, 608, "#55595d"), rect(776, 576, 788, 628, "#55595d"),
          circ(860, 545, 11, "#0b1b3a")]
    for x0, y0, x1, y1 in ((716, 598, 730, 606), (834, 598, 848, 606), (778, 532, 786, 546), (778, 658, 786, 672),
                           (734, 556, 744, 566), (820, 556, 830, 566), (734, 640, 744, 650), (820, 640, 830, 650)):
        b.append(rect(x0, y0, x1, y1, "#0b2a66"))
    b += [rect(895, 480, 898, 738, "#e8e8e8"), rect(652, 735, 893, 738, "#e8e8e8"), circ(1000, 668, 6, "#f2f2f2"), circ(1022, 668, 6, "#f2f2f2")]
    # LM393, SOIC-8
    for y in (766, 802, 840, 876):
        b += [rect(664, y - 9, 722, y + 9, "#cfd2d4"), rect(838, y - 9, 892, y + 9, "#cfd2d4")]
    b += [rect(718, 746, 842, 898, "#1b1b1b", "#000", 0.15, 0.2), circ(826, 882, 8, "#777"), circ(872, 897, 8, "#f2f2f2")]
    b += [chip_v(922, 578, 972, 682, "102"), chip_v(920, 752, 970, 862, "102")]
    # LEDs
    for y0 in (580, 810):
        b += [outline(985, y0 - 10, 1142, y0 + 62), rect(995, y0, 1132, y0 + 52, "#cfd2d4"), rect(1030, y0 + 3, 1098, y0 + 49, "#eef3d8", "#9aa08a", 0.12)]
    # silkscreen
    b += [circ(1060, 722, 57, "none", "#12365e", 0.2), circ(938, 727, 14, "none", "#e8e8e8", 0.18)]
    b += [text(1060, 543, "电源指示+", 1.35, 0, CJK), text(1225, 550, "MH", 1.25), text(1052, 892, "开关指示+", 1.25, 0, CJK)]
    s = ['<g id="breadboard">', '<g transform="translate(14 0) rotate(90)">', *b, '</g>']
    s += [f'<text x="{f(x)}" y="28.85" font-family="{FONT}" font-size="1.05" font-weight="bold" text-anchor="middle" fill="#f2f2f2">{n}</text>'
          for x, n in zip(PIN_X, NAMES)]
    # header: black plastic on the board edge, gold pins hanging below
    for x in PIN_X:
        s += [f'<rect x="{f(x-0.32)}" y="31.6" width="0.64" height="6.4" fill="#b8bcc0" stroke="#80858a" stroke-width="0.12"/>',
              f'<rect x="{f(x-1.27)}" y="29.2" width="2.54" height="2.8" fill="#151515" stroke="#3a3a3a" stroke-width="0.12"/>']
    s += [f'<rect id="connector{i}pin" x="{f(x-0.9)}" y="{f(PIN_Y-1)}" width="1.8" height="2" fill="none" stroke="none"/>' for i, x in enumerate(PIN_X)]
    s.append('</g>')
    return svg(14 / MM_IN, 38 / MM_IN, "0 0 14 38", s)

def schematic():
    s = ['<g id="schematic">', '<rect x="30" y="10" width="80" height="60" fill="#fff" stroke="#000" stroke-width="1"/>',
         f'<text x="84" y="38" font-family="{FONT}" font-size="7" text-anchor="middle" fill="#000">TCRT5000</text>',
         f'<text x="84" y="47" font-family="{FONT}" font-size="5" text-anchor="middle" fill="#000">line sensor</text>']
    for i, n in enumerate(NAMES):
        y = 20 + 14 * i
        s += [f'<line id="connector{i}pin" x1="10" y1="{y}" x2="30" y2="{y}" stroke="#000" stroke-width="1"/>',
              f'<rect id="connector{i}terminal" x="9.5" y="{y-0.5}" width="1" height="1" fill="none" stroke="none"/>',
              f'<text x="34" y="{y+2.3}" font-family="{FONT}" font-size="6.5" fill="#000">{n}</text>']
    s.append('</g>')
    return svg(1.2, 0.8, "0 0 120 80", s)

if __name__ == "__main__":
    assert all(abs((a - b) - 2.54) < 1e-9 for a, b in zip(PIN_X, PIN_X[1:]))
    write(HERE, "TCRT5000_Module", "TCRT5000_Line_Tracking_Module_01", "TCRT5000 Line Tracking Sensor Module", "U",
          ["TCRT5000", "line tracker", "infrared", "sensor infravermelho", "seguidor de linha", "LM393", "module"],
          "Blue TCRT5000 line-tracking module with LM393 comparator, 3.3-5 V. D0 is the digital output (threshold set by the trimpot), A0 the analog output. Pin order varies between batches: check your board's silkscreen.",
          [("VCC", "Supply 3.3-5 V", "male"), ("GND", "Ground", "male"), ("D0", "Digital output", "male"), ("A0", "Analog output", "male")],
          (breadboard(), schematic(), pcb(14, 32, [(x, 29) for x in PIN_X], [])))
