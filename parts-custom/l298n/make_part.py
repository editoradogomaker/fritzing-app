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
HOLES = [(2.65, 2.65), (40.35, 2.65), (2.65, 40.35), (40.35, 40.35)]

def f(v): return f"{v:.3f}".rstrip("0").rstrip(".")

# ---------------- breadboard: viewBox in mm ----------------
def breadboard():
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{46/MM_IN:.4f}in" height="{46/MM_IN:.4f}in" viewBox="0 0 46 46">', '<g id="breadboard">']
    hole_path = "".join(f"M{f(x+1.6)} {f(y)} a1.6 1.6 0 1 0 -3.2 0 a1.6 1.6 0 1 0 3.2 0 Z " for x, y in HOLES)
    s.append(f'<path fill-rule="evenodd" fill="#c42b1c" stroke="#7d160c" stroke-width="0.25" d="M1.2 0 H41.8 Q43 0 43 1.2 V41.8 Q43 43 41.8 43 H1.2 Q0 43 0 41.8 V1.2 Q0 0 1.2 0 Z {hole_path}"/>')
    # heatsink + L298 tab
    s.append('<rect x="7.6" y="1.2" width="27.8" height="14.6" fill="#1e1e1e" stroke="#000" stroke-width="0.2"/>')
    for i in range(7):
        x = 9.3 + i * 4.1
        s.append(f'<line x1="{f(x)}" y1="1.6" x2="{f(x)}" y2="15.4" stroke="#444" stroke-width="0.5"/>')
    s.append('<rect x="12" y="9" width="19" height="4.6" fill="#b9bcc0" stroke="#7a7d80" stroke-width="0.2"/><circle cx="21.5" cy="11.3" r="1.1" fill="#8a8d90"/>')
    # SMD diodes (4 each side)
    for k in range(4):
        y = 16.2 + k * 2.9
        s.append(f'<rect x="2.2" y="{f(y)}" width="4.9" height="2" fill="#222"/><rect x="36" y="{f(y)}" width="4.9" height="2" fill="#222"/>')
    # capacitors + regulator
    for cx, cy in ((14.6, 26.2), (29.3, 32.4)):
        s.append(f'<circle cx="{cx}" cy="{cy}" r="4.7" fill="#c9ccd0" stroke="#555" stroke-width="0.3"/><path d="M{cx-3.3} {cy-3.3} A4.7 4.7 0 0 0 {cx-3.3} {cy+3.3} L{cx} {cy+4.7} L{cx} {cy-4.7} Z" fill="#2a2a2a"/>')
    s.append('<rect x="25.8" y="23.4" width="6.4" height="6" fill="#222"/>')
    # blue screw terminals: left 2-pin, right 2-pin, bottom 3-pin
    def block(x, y, w, h, screws):
        s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="0.4" fill="#1d6fc4" stroke="#0e3f75" stroke-width="0.25"/>')
        for sx, sy in screws:
            s.append(f'<circle cx="{f(sx)}" cy="{f(sy)}" r="1.6" fill="#c8c8c8" stroke="#6b6b6b" stroke-width="0.25"/><line x1="{f(sx-1)}" y1="{f(sy)}" x2="{f(sx+1)}" y2="{f(sy)}" stroke="#555" stroke-width="0.3"/>')
    block(0.6, 23.8, 8.2, 11.4, [(C[6][3], C[6][4]), (C[7][3], C[7][4])])
    block(35.8, 23.2, 9.2, 10.8, [(C[9][3], C[9][4]), (C[8][3], C[8][4])])
    block(6.8, 36.4, 16.4, 8.6, [(C[10][3], C[10][4]), (C[11][3], C[11][4]), (C[12][3], C[12][4])])
    # 6-pin header (black base, gold pins) + two jumper caps
    s.append(f'<rect x="{f(HX0-1.27)}" y="{HY-1.27}" width="{f(6*P)}" height="{2*1.27}" fill="#111"/>')
    for i in range(6):
        x = C[i][3]
        s.append(f'<rect x="{f(x-0.6)}" y="{HY-0.6}" width="1.2" height="1.2" fill="#e0b84a"/>')
    for x in (C[0][3], C[5][3]):
        s.append(f'<rect x="{f(x-1.2)}" y="{f(HY-4.6)}" width="2.4" height="5.4" rx="0.3" fill="#151515" stroke="#000" stroke-width="0.15"/>')
    # silkscreen labels
    for i, t in enumerate(("", "IN1", "IN2", "IN3", "IN4", "")):
        if t:
            s.append(f'<text x="{f(C[i][3])}" y="42.7" font-family="{FONT}" font-size="1.5" fill="#f4f4f4" text-anchor="middle">{t}</text>')
    for i, t in ((10, "+12V"), (11, "GND"), (12, "+5V")):
        pass
    s.append(f'<text x="38.2" y="35.9" font-family="{FONT}" font-size="1.7" fill="#f4f4f4" text-anchor="middle">HW-095</text>')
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
<description>Red L298N dual H-bridge module (HW-095), 43 x 43 mm. Drives two DC motors or one stepper: IN1/IN2 and ENA control motor A (OUT1/OUT2), IN3/IN4 and ENB control motor B (OUT3/OUT4). Supply the motors on +12V and GND. The ENA/ENB jumpers keep the channels always enabled; remove them to use PWM speed control. Check OUT3/OUT4 order against the silkscreen of your board.</description>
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
