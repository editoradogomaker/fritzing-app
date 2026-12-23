#!/usr/bin/env python3
"""Generates L298N_HW095.fzpz (import in Fritzing: File > Import > Part...).
Module: red L298N dual H-bridge board "HW-095", 43 x 43 mm. Positions measured from photos (mm, origin = board top-left, top view)."""
import os, zipfile

MODULE_ID = "L298N_HW095_Motor_Driver_01"
NAME = "L298N_HW095"
FONT = "Droid Sans, Arial, sans-serif"
MM_IN = 25.4

# (name, description, type, x_mm, y_mm)  connector0..12
P = 2.54
HX0, HY = 23.5, 40.2
C = [
    ("ENA", "Enable motor A (jumper = always on; remove jumper to PWM)", "male", HX0, HY),
    ("IN1", "Motor A input 1", "male", HX0 + P, HY),
    ("IN2", "Motor A input 2", "male", HX0 + 2 * P, HY),
    ("IN3", "Motor B input 1", "male", HX0 + 3 * P, HY),
    ("IN4", "Motor B input 2", "male", HX0 + 4 * P, HY),
    ("ENB", "Enable motor B (jumper = always on; remove jumper to PWM)", "male", HX0 + 5 * P, HY),
    ("OUT1", "Motor A output 1 (screw terminal, left block, top)", "female", 3.6, 26.5),
    ("OUT2", "Motor A output 2 (screw terminal, left block, bottom)", "female", 3.6, 31.6),
    ("OUT3", "Motor B output 1 (screw terminal, right block, bottom)", "female", 39.9, 31.6),
    ("OUT4", "Motor B output 2 (screw terminal, right block, top)", "female", 39.9, 26.5),
    ("+12V", "Motor supply input, 5V-35V (screw terminal)", "female", 9.0, 39.5),
    ("GND", "Ground (screw terminal)", "female", 14.08, 39.5),
    ("+5V", "5V logic: output when the 5V-EN jumper is fitted (supply >7V), input when removed", "female", 19.16, 39.5),
]
HOLES = [(3.2, 3.2), (39.8, 3.2), (3.2, 39.6), (39.8, 39.6)]

def f(v): return f"{v:.3f}".rstrip("0").rstrip(".")

# ---------------- breadboard: viewBox in mm, traced from the real board photos ----------------
def breadboard():
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{46/MM_IN:.4f}in" height="{50.5/MM_IN:.4f}in" viewBox="0 -4.5 46 50.5">', '<g id="breadboard">']
    def box(x, y, w, h, fill, stroke="none", sw=0, rx=0):
        s.append(f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    def dot(x, y, r, fill, stroke="none", sw=0):
        s.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    def label(x, y, t, size=1.6, fill="#f4f4f4", rot=0):
        s.append(f'<text transform="translate({f(x)} {f(y)}) rotate({rot})" font-family="{FONT}" font-size="{size}" font-weight="bold" fill="{fill}" text-anchor="middle">{t}</text>')
    hole_path = "".join(f"M{f(x+1.6)} {f(y)} a1.6 1.6 0 1 0 -3.2 0 a1.6 1.6 0 1 0 3.2 0 Z " for x, y in HOLES)
    s.append(f'<path fill-rule="evenodd" fill="#b8321f" stroke="#7d160c" stroke-width="0.25" d="M1.2 0 H41.8 Q43 0 43 1.2 V41.8 Q43 43 41.8 43 H1.2 Q0 43 0 41.8 V1.2 Q0 0 1.2 0 Z {hole_path}"/>')
    for x, y in HOLES:
        dot(x, y, 2.1, "none", "#e9d9d4", 0.3)
    # copper areas visible under the solder mask
    for x, y, w, h in ((8.5, 17.6, 27, 3.4), (22, 21, 14, 2), (9.5, 22, 3, 8), (23.5, 28.5, 3, 7), (1, 8.6, 7.4, 13.4)):
        box(x, y, w, h, "#cd4429", rx=0.4)
    # 8 freewheeling diodes (M7), 4 each side, with silkscreen brackets
    for x0, ys in ((2.0, (9.16, 12.64, 16.0, 19.52)), (36.6, (9.4, 12.6, 16.0, 19.5))):
        for y in ys:
            box(x0 - 1.2, y - 1.5, 6.8, 3.0, "none", "#f0e6e2", 0.18, 0.5)
            box(x0 - 0.6, y - 0.8, 1.2, 1.6, "#d4d6d8"); box(x0 + 3.8, y - 0.8, 1.2, 1.6, "#d4d6d8")
            box(x0, y - 1.15, 4.4, 2.3, "#1b1b1b", rx=0.2)
            label(x0 + 2.4, y + 0.45, "M7", 1.2, "#9a9a9a")
    # IC: 7 rear pads and 8 long front legs
    for i in range(7):
        dot(14.1 + i * 2.54, 14.9, 0.65, "#cfd2d4")
    for i in range(8):
        x = 12.85 + i * 2.54
        box(x - 0.45, 12.3, 0.9, 6.0, "#d6d8da", "#8c8f92", 0.12, 0.3)
        dot(x, 18.5, 0.85, "#e4e6e8", "#8c8f92", 0.15); dot(x, 18.5, 0.35, "#8c8f92")
    # heatsink seen from above: 6 fins reaching past the top edge, base and side walls
    box(7.0, 3.7, 28.6, 2.0, "#3d3f41", "#17181a", 0.25)
    for x in (7.0, 12.2, 17.8, 24.3, 29.8, 34.6):
        box(x, -4.2, 1.0, 8.1, "#4a4d50", "#17181a", 0.2)
        box(x + 0.15, -4.0, 0.3, 7.7, "#80858a")
    box(7.0, 5.5, 2.6, 8.4, "#2c2d2f", "#111", 0.2); box(33.6, 5.5, 2.0, 8.4, "#2c2d2f", "#111", 0.2)
    # L298N body, metal tab and screw
    box(9.6, 5.6, 24.4, 8.0, "#171717", "#000", 0.2)
    box(11.6, 5.0, 19.4, 2.7, "#c6c9c4", "#7f827e", 0.2)
    box(11.6, 5.0, 19.4, 0.7, "#e6e8e4")
    dot(21.2, 8.3, 1.5, "#b9bcbf", "#5d6063", 0.25); box(20.3, 8.05, 1.8, 0.5, "#5d6063")
    # 78M05 regulator
    box(23.1, 22.4, 1.8, 0.9, "#c9ccd0"); box(23.1, 26.6, 1.8, 0.9, "#c9ccd0")
    box(29.9, 21.8, 1.8, 6.4, "#cfd2d4", "#8c8f92", 0.15)
    box(24.9, 21.8, 5.6, 6.4, "#232323", "#000", 0.15, 0.2); dot(28.9, 25.0, 0.6, "#3c3c3c")
    # electrolytic capacitors 220 uF 35 V
    for cx, cy in ((14.6, 25.65), (29.2, 32.6)):
        box(cx - 4.5, cy - 4.4, 9.0, 8.8, "#202022", rx=1.4)
        box(cx - 5.4, cy - 0.7, 1.2, 1.4, "#cfd2d4"); box(cx + 4.2, cy - 0.7, 1.2, 1.4, "#cfd2d4")
        dot(cx, cy, 4.3, "#d5d8da", "#73777a", 0.3)
        s.append(f'<path d="M{f(cx+2.5)} {f(cy-3.5)} A4.3 4.3 0 0 1 {f(cx+2.5)} {f(cy+3.5)} Z" fill="#1d1d1f"/>')
        for dy, t in ((-2.2, "VT"), (-0.1, "35V"), (2.0, "220")):
            s.append(f'<text transform="translate({f(cx-0.7)} {f(cy+dy)}) rotate(180)" y="0.7" font-family="{FONT}" font-size="2" font-weight="bold" fill="#1a1a1a" text-anchor="middle">{t}</text>')
    # silkscreen outlines around the jumper, resistor and LED
    for x, y, w, h in ((8.8, 31.0, 5.8, 3.2), (15.0, 30.7, 4.6, 2.4), (19.8, 30.5, 2.2, 3.8)):
        box(x, y, w, h, "none", "#f0e6e2", 0.18, 0.4)
    # 102 resistor and power LED
    box(15.4, 31.0, 3.8, 1.8, "#d4d6d8"); box(16.0, 31.0, 2.6, 1.8, "#1b1b1b"); label(17.3, 32.35, "102", 1.3, "#e8e8e8")
    box(20.2, 30.9, 1.4, 3.0, "#e8ead8", "#9aa08a", 0.15); box(20.2, 30.9, 1.4, 0.6, "#cfd2d4"); box(20.2, 33.3, 1.4, 0.6, "#cfd2d4")
    # 5V-enable jumper
    box(9.2, 31.2, 5.0, 2.8, "#141414", "#000", 0.15, 0.3); box(10.0, 32.3, 3.4, 0.6, "#c9a94f"); dot(10.5, 32.6, 0.4, "#e0c46a"); dot(13.0, 32.6, 0.4, "#e0c46a")
    # blue screw terminals
    def block(x, y, w, h, screws):
        box(x, y, w, h, "#2455c4", "#122f78", 0.25, 0.4)
        for sx, sy in screws:
            box(sx - 2.3, sy - 2.25, 4.6, 4.5, "#1d47a8", rx=0.5)
            dot(sx, sy, 1.75, "#d3d6d9", "#63676b", 0.25)
            box(sx - 1.2, sy - 0.22, 2.4, 0.44, "#6a6e72"); box(sx - 0.22, sy - 1.2, 0.44, 2.4, "#6a6e72")
    block(0.5, 23.5, 8.2, 11.1, [C[6][3:5], C[7][3:5]])
    block(35.9, 22.9, 8.4, 11.0, [C[9][3:5], C[8][3:5]])
    block(5.8, 35.9, 16.0, 8.9, [C[10][3:5], C[11][3:5], C[12][3:5]])
    box(1.5, 28.8, 6.0, 0.5, "#0f2766"); box(37.0, 28.8, 6.0, 0.5, "#0f2766")
    # input header (IN1-IN4) and the ENA / ENB jumpers
    box(HX0 - 1.27, HY - 2.2, 6 * P, 3.8, "#161616", "#000", 0.15)
    for i in range(1, 5):
        x = C[i][3]
        box(x - 1.15, HY - 2.1, 2.3, 3.6, "#1f1f1f", "#000", 0.12)
        box(x - 0.35, HY - 2.0, 0.7, 2.4, "#e6d9a8", "#8f8250", 0.1)
    for x in (C[0][3], C[5][3]):
        box(x - 1.2, HY - 3.6, 2.4, 5.4, "#121212", "#3a3a3a", 0.18, 0.4); box(x - 0.4, HY - 2.4, 0.8, 2.8, "#d9cfa0")
    # silkscreen
    label(3.6, 22.6, "OUT1", 1.9); label(3.0, 36.9, "OUT2", 1.9)
    label(40.1, 22.6, "OUT4", 1.9); label(40.1, 35.6, "OUT3", 1.9)
    label(40.07, 37.07, "HW-095", 1.3)
    label(12.0, 20.6, "L298N", 2.1)
    label(11.7, 30.85, "5VEN", 1.2)
    for i, t in ((10, "12V"), (11, "GND"), (12, "5V")):
        label(10.3 if t == "12V" else C[i][3], 35.6, t, 1.5)
    for i, t in enumerate(("ENA", "IN1", "IN2", "IN3", "IN4", "ENB")):
        label(C[i][3], 42.75, t, 1.2)
    # connector hit areas (last, so they sit on top)
    for i, (n, d, t, x, y) in enumerate(C):
        r = 1.1 if i < 6 else 1.7
        s.append(f'<rect id="connector{i}pin" x="{f(x-r)}" y="{f(y-r)}" width="{f(2*r)}" height="{f(2*r)}" fill="none" stroke="none"/>')
    s += ['</g>', '</svg>']
    return "\n".join(s)

# ---------------- schematic: 1 unit = 0.01in ----------------
LEFT = [0, 1, 2, 3, 4, 5]          # ENA IN1..IN4 ENB
RIGHT = [6, 7, 8, 9]               # OUT1..OUT4
def schematic():
    s = ['<svg xmlns="http://www.w3.org/2000/svg" width="1.4in" height="1.4in" viewBox="0 0 140 140">', '<g id="schematic">',
         '<rect x="30" y="20" width="80" height="100" fill="#fff" stroke="#000" stroke-width="1"/>',
         f'<text x="70" y="70" font-family="{FONT}" font-size="8" text-anchor="middle" fill="#000">L298N</text>',
         f'<text x="70" y="80" font-family="{FONT}" font-size="5" text-anchor="middle" fill="#000">dual H-bridge</text>',
         f'<text x="70" y="90" font-family="{FONT}" font-size="4.5" text-anchor="middle" fill="#000">HW-095</text>']
    def pin(i, x1, y1, x2, y2, tx, ty, anchor, rot=False):
        n = C[i][0]
        s.append(f'<line id="connector{i}pin" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#000" stroke-width="1"/>')
        s.append(f'<rect id="connector{i}terminal" x="{x1-0.5}" y="{y1-0.5}" width="1" height="1" fill="none" stroke="none"/>')
        s.append(f'<text x="{tx}" y="{ty}" font-family="{FONT}" font-size="6.5" text-anchor="{anchor}" fill="#000">{n}</text>')
    for k, i in enumerate(LEFT):
        y = 35 + 10 * k
        pin(i, 10, y, 30, y, 34, y + 2.3, "start")
    for k, i in enumerate(RIGHT):
        y = 35 + 10 * k
        pin(i, 130, y, 110, y, 106, y + 2.3, "end")
    pin(10, 50, 0, 50, 20, 50, 29, "middle")
    pin(12, 90, 0, 90, 20, 90, 29, "middle")
    pin(11, 70, 140, 70, 120, 70, 116, "middle")
    s += ['</g>', '</svg>']
    return "\n".join(s)

# ---------------- pcb: 1 unit = 0.001in (mil) ----------------
K = 1000 / MM_IN
def pcb():
    W = 43 * K
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{43/MM_IN:.4f}in" height="{43/MM_IN:.4f}in" viewBox="0 0 {f(W)} {f(W)}">', '<g id="silkscreen">',
         f'<rect x="5" y="5" width="{f(W-10)}" height="{f(W-10)}" fill="none" stroke="#fff" stroke-width="10"/>']
    for x, y in HOLES:
        s.append(f'<circle cx="{f(x*K)}" cy="{f(y*K)}" r="{f(1.6*K)}" fill="none" stroke="#fff" stroke-width="8"/>')
    s.append(f'<text x="{f(W/2)}" y="{f(W*0.42)}" font-family="{FONT}" font-size="90" text-anchor="middle" fill="#fff">L298N HW-095</text>')
    s += ['</g>', '<g id="copper1"><g id="copper0">']
    for i, (n, d, t, x, y) in enumerate(C):
        r, sw = (30, 18) if i < 6 else (50, 28)
        s.append(f'<circle id="connector{i}pad" cx="{f(x*K)}" cy="{f(y*K)}" r="{r}" fill="none" stroke="#F7BD13" stroke-width="{sw}"/>')
    s += ['</g></g>', '</svg>']
    return "\n".join(s)

def fzp():
    conns = []
    for i, (n, d, t, x, y) in enumerate(C):
        conns.append(f"""<connector id='connector{i}' type='{t}' name='{n}'>
<description>{d}</description>
<views>
<breadboardView><p layer='breadboard' svgId='connector{i}pin'/></breadboardView>
<schematicView><p layer='schematic' svgId='connector{i}pin' terminalId='connector{i}terminal'/></schematicView>
<pcbView><p layer='copper0' svgId='connector{i}pad'/><p layer='copper1' svgId='connector{i}pad'/></pcbView>
</views>
</connector>""")
    return f"""<?xml version='1.0' encoding='UTF-8'?>
<module fritzingVersion='1.0.8' moduleId='{MODULE_ID}'>
<version>1</version>
<author>custom</author>
<title>L298N Dual H-Bridge Motor Driver (HW-095)</title>
<label>U</label>
<date>2026-12-17</date>
<tags><tag>L298N</tag><tag>HW-095</tag><tag>H-bridge</tag><tag>motor driver</tag><tag>ponte H</tag><tag>DC motor</tag><tag>stepper</tag></tags>
<properties>
<property name='family'>Motor driver</property>
<property name='type'>L298N H-bridge module</property>
<property name='part number'>HW-095</property>
<property name='pins'>13</property>
</properties>
<description>Red L298N dual H-bridge module (HW-095), 43 x 43 mm. Drives two DC motors or one stepper: IN1/IN2 and ENA control motor A (OUT1/OUT2), IN3/IN4 and ENB control motor B (OUT3/OUT4). Supply the motors on +12V and GND. The ENA/ENB jumpers keep the channels always enabled; remove them to use PWM speed control. Terminals: OUT1 (left top), OUT2 (left bottom), OUT4 (right top), OUT3 (right bottom).</description>
<views>
<breadboardView><layers image='breadboard/{NAME}_breadboard.svg'><layer layerId='breadboard'/></layers></breadboardView>
<schematicView><layers image='schematic/{NAME}_schematic.svg'><layer layerId='schematic'/></layers></schematicView>
<pcbView><layers image='pcb/{NAME}_pcb.svg'><layer layerId='copper1'/><layer layerId='silkscreen'/><layer layerId='copper0'/></layers></pcbView>
<iconView><layers image='breadboard/{NAME}_breadboard.svg'><layer layerId='icon'/></layers></iconView>
</views>
<connectors>
{chr(10).join(conns)}
</connectors>
</module>
"""

if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), NAME + ".fzpz")
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(f"part.{NAME}.fzp", fzp())
        z.writestr(f"svg.breadboard.{NAME}_breadboard.svg", breadboard())
        z.writestr(f"svg.schematic.{NAME}_schematic.svg", schematic())
        z.writestr(f"svg.pcb.{NAME}_pcb.svg", pcb())
    print("wrote", out)
