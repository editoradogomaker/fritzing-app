#!/usr/bin/env python3
"""Generates TCRT5000.fzpz (import in Fritzing: File > Import > Part...).
Source of the numbers: Vishay TCRT5000 datasheet (doc 83760, rev 1.7), package drawing 6.550-5146.01-4."""
import os, zipfile

MODULE_ID = "TCRT5000_Reflective_Sensor_01"
NAME = "TCRT5000"
# connector0..3 -> (name, description)
PINS = [("C", "Collector (phototransistor)"), ("E", "Emitter (phototransistor)"),
        ("A", "Anode (IR LED)"), ("K", "Cathode (IR LED)")]
FONT = "Droid Sans, Arial, sans-serif"

# ---- breadboard: top view (like the breadboard itself), 1 unit = 0.01in.
# The real part straddles the breadboard's center channel: the two lead columns (5.5mm in the datasheet)
# land 0.3in apart, one on each side of the channel; the lead rows are 0.1in apart (adjacent strips).
# Datasheet top view rotated 90deg CCW: LED (A, K) on top, phototransistor (C, E) at the bottom.
CX, CY = 25, 23
LEGS = [(20, 38), (30, 38), (20, 8), (30, 8)]  # connector0..3 = C, E, A, K

def breadboard():
    s = ['<svg xmlns="http://www.w3.org/2000/svg" width="0.5in" height="0.46in" viewBox="0 0 50 46">', '<g id="breadboard">',
         '<rect x="13.6" y="2.9" width="22.8" height="40.2" rx="1" fill="#141414" stroke="#000" stroke-width="0.4"/>',
         # mounting clips on both long sides, at the channel
         '<rect x="11.2" y="19" width="2.4" height="8" fill="#141414"/><rect x="36.4" y="19" width="2.4" height="8" fill="#141414"/>',
         # IR LED lens (clear blue, top) and phototransistor lens (dark, bottom)
         '<circle cx="25" cy="12.2" r="3.2" fill="#3f8fe0" stroke="#1b5aa0" stroke-width="0.3"/><circle cx="25" cy="12.2" r="1.7" fill="#8cc4ff"/>',
         '<circle cx="25" cy="33.8" r="3.2" fill="#2e2e2e" stroke="#000" stroke-width="0.3"/>',
         f'<text x="25" y="24.2" font-family="{FONT}" font-size="2.6" fill="#8a8a8a" text-anchor="middle">TCRT5000</text>']
    for i, (x, y) in enumerate(LEGS):  # silver leads seen from above + letter
        s.append(f'<circle cx="{x}" cy="{y}" r="1.7" fill="#d0d0d0" stroke="#8c8c8c" stroke-width="0.3"/><circle cx="{x}" cy="{y}" r="0.6" fill="#555"/>')
        lx, anchor = (x - 3.2, "end") if x < CX else (x + 3.2, "start")
        s.append(f'<text x="{lx}" y="{y+1.1}" font-family="{FONT}" font-size="3.2" fill="#e6e6e6" text-anchor="{anchor}">{PINS[i][0]}</text>')
    for i, (x, y) in enumerate(LEGS):
        s.append(f'<rect id="connector{i}pin" x="{x-1.5}" y="{y-1.5}" width="3" height="3" fill="none" stroke="none"/>')
    s += ['</g>', '</svg>']
    return "\n".join(s)

# ---- schematic: 1 unit = 0.01in, pins 0.2in long, C/E left, A/K right
def schematic():
    s = ['<svg xmlns="http://www.w3.org/2000/svg" width="1.6in" height="0.8in" viewBox="0 0 160 80">', '<g id="schematic">',
         '<rect x="30" y="5" width="100" height="70" fill="#fff" stroke="#000" stroke-width="1"/>',
         f'<text x="80" y="14" font-family="{FONT}" font-size="7" text-anchor="middle" fill="#000">TCRT5000</text>',
         # phototransistor symbol
         '<path d="M30 25 H62 V32 M30 55 H62 V48 M56 33 V47 M56 38 L62 32 M56 42 L62 48" fill="none" stroke="#000" stroke-width="1"/>',
         '<polygon points="62,48 58,47 60.5,44.5" fill="#000"/>',
         # IR LED symbol
         '<path d="M130 25 H110 V32 M130 55 H110 V44 M104 44 H116" fill="none" stroke="#000" stroke-width="1"/>',
         '<polygon points="104,32 116,32 110,44" fill="none" stroke="#000" stroke-width="1"/>',
         # light arrows LED -> transistor
         '<path d="M100 31 L84 39 M100 38 L84 46" fill="none" stroke="#000" stroke-width="0.8"/>',
         '<polygon points="84,39 88,34.5 89,38.5" fill="#000"/><polygon points="84,46 88,41.5 89,45.5" fill="#000"/>']
    for i, (n, _) in enumerate(PINS):
        left = i < 2
        y = 25 if i in (0, 2) else 55
        x1, x2 = (10, 30) if left else (150, 130)
        s.append(f'<text x="{34 if left else 126}" y="{y-2.5}" font-family="{FONT}" font-size="6.5" text-anchor="{"start" if left else "end"}" fill="#000">{n}</text>')
        s.append(f'<line id="connector{i}pin" x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="#000" stroke-width="1"/>')
        s.append(f'<rect id="connector{i}terminal" x="{x1-0.5}" y="{y-0.5}" width="1" height="1" fill="none" stroke="none"/>')
    s += ['</g>', '</svg>']
    return "\n".join(s)

# ---- pcb: 1 unit = 0.001in. Footprint from the datasheet: 5.5mm between columns, 2.54mm between rows
def pcb():
    mm = 1000 / 25.4
    cx, cy = 300, 200
    dx, dy = 2.75 * mm, 1.27 * mm
    pads = [(cx - dx, cy - dy), (cx - dx, cy + dy), (cx + dx, cy - dy), (cx + dx, cy + dy)]  # C, E, A, K (top view)
    bw, bh = 10.2 * mm / 2, 5.8 * mm / 2
    s = ['<svg xmlns="http://www.w3.org/2000/svg" width="0.6in" height="0.4in" viewBox="0 0 600 400">', '<g id="silkscreen">',
         f'<rect x="{cx-bw:.1f}" y="{cy-bh:.1f}" width="{2*bw:.1f}" height="{2*bh:.1f}" fill="none" stroke="#fff" stroke-width="8"/>',
         f'<circle cx="{cx}" cy="{cy-1.9*mm:.1f}" r="{1.25*mm:.1f}" fill="none" stroke="#fff" stroke-width="6"/>',
         f'<circle cx="{cx}" cy="{cy+1.9*mm:.1f}" r="{1.25*mm:.1f}" fill="none" stroke="#fff" stroke-width="6"/>',
         f'<text x="{cx}" y="{cy-bh-40:.1f}" font-family="{FONT}" font-size="36" text-anchor="middle" fill="#fff">TCRT5000</text>']
    for (x, y), n in zip(pads, ("C", "E", "A", "K")):
        s.append(f'<text x="{x - 70 if n in "CE" else x + 70:.1f}" y="{y+12:.1f}" font-family="{FONT}" font-size="34" text-anchor="middle" fill="#fff">{n}</text>')
    s += ['</g>', '<g id="copper1"><g id="copper0">']
    for i, (x, y) in enumerate(pads):
        s.append(f'<circle id="connector{i}pad" cx="{x:.2f}" cy="{y:.2f}" r="33" fill="none" stroke="#F7BD13" stroke-width="19"/>')
    s += ['</g></g>', '</svg>']
    return "\n".join(s)

def fzp():
    conns = []
    for i, (n, d) in enumerate(PINS):
        conns.append(f"""<connector id='connector{i}' type='male' name='{n}'>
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
<title>TCRT5000 Reflective Optical Sensor</title>
<label>U</label>
<date>2026-12-07</date>
<tags><tag>TCRT5000</tag><tag>reflective sensor</tag><tag>infrared</tag><tag>IR</tag><tag>line follower</tag><tag>Vishay</tag></tags>
<properties>
<property name='family'>Reflective Optical Sensor</property>
<property name='type'>TCRT5000</property>
<property name='package'>THT</property>
<property name='variant'>variant 1</property>
<property name='part number'>TCRT5000</property>
</properties>
<description>Vishay TCRT5000 reflective optical sensor: IR LED (A, K) + phototransistor (C, E). Body 10.2 x 5.8 x 7 mm. Top-view breadboard drawing: straddles the breadboard channel (leads 0.3in across, 0.1in along); the PCB footprint follows the datasheet (5.5 x 2.54 mm).</description>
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
