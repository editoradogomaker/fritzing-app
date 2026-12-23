#!/usr/bin/env python3
"""TCRT5000 line-tracking module (blue board, 32 x 14 mm), sensor face (the front), header pointing down."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from fzpz import FONT, MM_IN, f, svg, pcb, write

PIN_X = [3.19, 5.73, 8.27, 10.81]  # VCC, GND, D0, A0 (2.54 mm pitch, VCC leftmost)
PIN_Y = 37.0
NAMES = ["VCC", "GND", "D0", "A0"]

def rect(x, y, w, h, fill, stroke="none", sw=0, rx=0):
    return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'

def circ(x, y, r, fill, stroke="none", sw=0):
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'

def path(d, fill="none", stroke="none", sw=0):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'

def joint(x, y, r=0.8):  # tinned solder joint
    return circ(x, y, r, "#c9cdd0", "#7f8a90", 0.15) + circ(x - r * 0.2, y - r * 0.2, r * 0.4, "#f4f4f4")

def breadboard():
    hole = "M8.6 22.8 a1.6 1.6 0 1 0 -3.2 0 a1.6 1.6 0 1 0 3.2 0 Z"
    s = ['<g id="breadboard">',
         f'<path fill-rule="evenodd" d="M0.6 0 H13.4 Q14 0 14 0.6 V31.4 Q14 32 13.4 32 H0.6 Q0 32 0 31.4 V0.6 Q0 0 0.6 0 Z {hole}" fill="#1c4f86" stroke="#0d2c4f" stroke-width="0.2"/>',
         circ(7, 22.8, 1.7, "none", "#8d7f5e", 0.22)]
    # copper traces under the solder mask
    for d in ("M3.19 29.6 V27 L1.3 25 V14.8 L4 13.4", "M8.27 29.6 V26 L11.5 22.8 V16 L9.8 11.3", "M10.81 29.6 V25 L12.9 23 V3.8",
              "M5.73 29.6 V26.5 L4 24.8 V18.1 L6.6 15.3"):
        s.append(path(d, stroke="#17426f", sw=0.45))
    # spare plated holes beside the sensor
    for x, y in ((1.1, 2.3), (12.9, 1.1), (12.9, 3.8)):
        s += [circ(x, y, 0.62, "#b9bec2"), circ(x, y, 0.28, "#0d2c4f")]
    # trimpot joints (the trimpot is on the other face)
    s += [joint(4, 13.4), joint(4, 18.1), joint(6.6, 15.3)]
    # sensor leads and their joints
    for x in (4.2, 9.8):
        s += [joint(x, 11.3), rect(x - 0.25, 8.8, 0.5, 2.5, "#c9cdd0", "#6f777d", 0.08)]
    # TCRT5000: top face, then the front face that carries the name
    s += [rect(2, 1.2, 10, 6, "#242424", "#000", 0.15, 0.3),
          path("M6.3 7.2 V1.9 L7.7 0.5 V7.2 Z", "#323232", "#000", 0.12),
          circ(4.3, 4.1, 1.75, "#0e0e10", "#4a4a4e", 0.2), circ(3.85, 3.55, 0.35, "#9a9aa2"),
          circ(9.8, 4.1, 1.75, "#1c2f8f", "#4d68d8", 0.25), circ(9.3, 3.5, 0.45, "#a9bcff"),
          path("M2 7.2 H12 L11.6 9.6 H2.4 Z", "#161616", "#000", 0.12), rect(6.4, 9.6, 1.2, 1.5, "#161616"),
          f'<text x="7" y="8.95" font-family="{FONT}" font-size="1.55" font-weight="bold" text-anchor="middle" fill="#8f8f8f">TCRT5000</text>']
    # header pads, names printed upwards, pins leaving the bottom edge
    s += [rect(PIN_X[0] - 0.8, 28.8, 1.6, 1.6, "#c9cdd0", "#7f8a90", 0.15), circ(PIN_X[0], 29.6, 0.35, "#f4f4f4")]
    s += [joint(x, 29.6) for x in PIN_X[1:]]
    s += [f'<text transform="translate({f(x + 0.45)} 28.3) rotate(-90)" font-family="{FONT}" font-size="1.3" font-weight="bold" fill="#f2f2f2">{n}</text>'
          for x, n in zip(PIN_X, NAMES)]
    for x in PIN_X:
        s += [rect(x - 0.32, 33.4, 0.64, 4.6, "#b8bcc0", "#80858a", 0.12), rect(x - 1.22, 32.05, 2.44, 1.6, "#151515", "#3a3a3a", 0.12)]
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
    assert all(abs((b - a) - 2.54) < 1e-9 for a, b in zip(PIN_X, PIN_X[1:]))
    write(HERE, "TCRT5000_Module", "TCRT5000_Line_Tracking_Module_01", "TCRT5000 Line Tracking Sensor Module", "U",
          ["TCRT5000", "line tracker", "infrared", "sensor infravermelho", "seguidor de linha", "LM393", "module"],
          "Blue TCRT5000 line-tracking module with LM393 comparator, 3.3-5 V. D0 is the digital output (threshold set by the trimpot), A0 the analog output. Pin order varies between batches: check your board's silkscreen.",
          [("VCC", "Supply 3.3-5 V", "male"), ("GND", "Ground", "male"), ("D0", "Digital output", "male"), ("A0", "Analog output", "male")],
          (breadboard(), schematic(), pcb(14, 32, [(x, 29) for x in PIN_X], [])))
