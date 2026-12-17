#!/usr/bin/env python3
"""Generates CD4511BE.fzpz (import in Fritzing: File > Import > Part...).
Pinout: TI CD4511B datasheet (SCHS072B), top view, PDIP (N) 16. DIP-16 300 mil: 2.54mm pitch, 7.62mm between rows."""
import os, zipfile

MODULE_ID = "CD4511BE_BCD_7Seg_Decoder_01"
NAME = "CD4511BE"
FONT = "Droid Sans, Arial, sans-serif"
# connector0..15 = pin 1..16
PINS = [("B", "BCD input B (weight 2)"), ("C", "BCD input C (weight 4)"), ("LT", "Lamp test (active low)"),
        ("BL", "Blanking (active low)"), ("LE", "Latch enable / strobe (datasheet: LE/STROBE)"),
        ("D", "BCD input D (weight 8)"), ("A", "BCD input A (weight 1)"), ("VSS", "Ground (0V)"),
        ("e", "Segment e output"), ("d", "Segment d output"), ("c", "Segment c output"), ("b", "Segment b output"),
        ("a", "Segment a output"), ("g", "Segment g output"), ("f", "Segment f output"), ("VDD", "Supply voltage (3V to 18V)")]

# ---- breadboard: top view, 1 unit = 0.01in. Pin 1 bottom-left, pins 1-8 along the bottom, 9-16 back along the top.
# Rows 0.3in apart (straddles the breadboard channel), pitch 0.1in.
W, H = 80, 36
def pin_xy(i):  # i = 0..15
    return (5 + 10 * i, 33) if i < 8 else (5 + 10 * (15 - i), 3)

def breadboard():
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W/100}in" height="{H/100}in" viewBox="0 0 {W} {H}">', '<g id="breadboard">']
    for i in range(16):  # silver legs: stub out of the body down to the hole position
        x, y = pin_xy(i)
        y0, y1 = (30.5, y + 1.6) if i < 8 else (y - 1.6, 5.5)
        s.append(f'<rect x="{x-1.6}" y="{y0}" width="3.2" height="{y1-y0}" fill="#c9c9c9" stroke="#8c8c8c" stroke-width="0.3"/>')
    s += ['<rect x="2" y="5.5" width="76" height="25" rx="1" fill="#1d1d1d" stroke="#000" stroke-width="0.4"/>',
          '<path d="M2 14.5 A3.5 3.5 0 0 1 2 21.5 Z" fill="#000"/>',          # notch at pin-1 end
          '<circle cx="10.5" cy="24" r="1.4" fill="#e8e8e8"/>',                 # pin 1 dot
          f'<text x="40" y="20.2" font-family="{FONT}" font-size="7.5" fill="#f0f0f0" text-anchor="middle">CD4511BE</text>']
    for i, (n, _) in enumerate(PINS):
        x, y = pin_xy(i)
        ty = 29.2 if i < 8 else 9.6
        s.append(f'<text x="{x}" y="{ty}" font-family="{FONT}" font-size="3" fill="#c8c8c8" text-anchor="middle">{n}</text>')
    for i in range(16):
        x, y = pin_xy(i)
        s.append(f'<rect id="connector{i}pin" x="{x-1.5}" y="{y-1.5}" width="3" height="3" fill="none" stroke="none"/>')
    s += ['</g>', '</svg>']
    return "\n".join(s)

# ---- schematic: 1 unit = 0.01in. Inputs left, segment outputs right, VDD top, VSS bottom.
LEFT = ["D", "C", "B", "A", "LE", "BL", "LT"]
RIGHT = ["a", "b", "c", "d", "e", "f", "g"]
IDX = {n: i for i, (n, _) in enumerate(PINS)}

def schematic():
    s = ['<svg xmlns="http://www.w3.org/2000/svg" width="1.4in" height="1.4in" viewBox="0 0 140 140">', '<g id="schematic">',
         '<rect x="30" y="20" width="80" height="100" fill="#fff" stroke="#000" stroke-width="1"/>',
         f'<text x="70" y="72" font-family="{FONT}" font-size="7" text-anchor="middle" fill="#000">CD4511</text>',
         f'<text x="70" y="82" font-family="{FONT}" font-size="5" text-anchor="middle" fill="#000">BCD to 7-seg</text>',
         f'<text x="70" y="29" font-family="{FONT}" font-size="6.5" text-anchor="middle" fill="#000">VDD</text>',
         f'<text x="70" y="116" font-family="{FONT}" font-size="6.5" text-anchor="middle" fill="#000">VSS</text>']
    def pin(n, x1, y1, x2, y2):
        i = IDX[n]
        s.append(f'<line id="connector{i}pin" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#000" stroke-width="1"/>')
        s.append(f'<rect id="connector{i}terminal" x="{x1-0.5}" y="{y1-0.5}" width="1" height="1" fill="none" stroke="none"/>')
    for k, n in enumerate(LEFT):
        y = 35 + 10 * k
        s.append(f'<text x="34" y="{y+2.3}" font-family="{FONT}" font-size="6.5" fill="#000">{n}</text>')
        pin(n, 10, y, 30, y)
    for k, n in enumerate(RIGHT):
        y = 35 + 10 * k
        s.append(f'<text x="106" y="{y+2.3}" font-family="{FONT}" font-size="6.5" text-anchor="end" fill="#000">{n}</text>')
        pin(n, 130, y, 110, y)
    pin("VDD", 70, 0, 70, 20)
    pin("VSS", 70, 140, 70, 120)
    s += ['</g>', '</svg>']
    return "\n".join(s)

# ---- pcb: 1 unit = 0.001in. DIP-16, columns 0.3in apart, pitch 0.1in, pin 1 top-left.
def pcb():
    s = ['<svg xmlns="http://www.w3.org/2000/svg" width="0.5in" height="1in" viewBox="0 0 500 1000">', '<g id="silkscreen">',
         '<path d="M140 100 H225 A25 25 0 0 0 275 100 H360 V900 H140 Z" fill="none" stroke="#fff" stroke-width="10"/>',
         f'<text x="250" y="500" font-family="{FONT}" font-size="50" text-anchor="middle" fill="#fff" transform="rotate(-90 250 500)">CD4511BE</text>',
         '</g>', '<g id="copper1"><g id="copper0">']
    for i in range(16):
        x, y = (100, 150 + 100 * i) if i < 8 else (400, 150 + 100 * (15 - i))
        if i == 0:
            s.append(f'<rect id="connector0pad" x="{x-33}" y="{y-33}" width="66" height="66" fill="none" stroke="#F7BD13" stroke-width="19"/>')
        else:
            s.append(f'<circle id="connector{i}pad" cx="{x}" cy="{y}" r="33" fill="none" stroke="#F7BD13" stroke-width="19"/>')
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
<title>CD4511BE BCD-to-7-Segment Latch/Decoder/Driver</title>
<label>IC</label>
<date>2026-12-17</date>
<tags><tag>CD4511</tag><tag>CD4511BE</tag><tag>4511</tag><tag>BCD</tag><tag>7-segment</tag><tag>decoder</tag><tag>CMOS</tag><tag>Texas Instruments</tag></tags>
<properties>
<property name='family'>CMOS BCD to 7-segment decoder</property>
<property name='type'>CD4511BE</property>
<property name='package'>DIP (Dual Inline) [THT]</property>
<property name='pins'>16</property>
<property name='variant'>variant 1</property>
<property name='part number'>CD4511BE</property>
</properties>
<description>Texas Instruments CD4511B CMOS BCD-to-7-segment latch/decoder/driver, PDIP-16 (suffix E). Drives common-cathode displays (up to 25 mA per output). Straddles the breadboard channel: rows 0.3in apart, pitch 0.1in. Pin 1 at bottom-left in the breadboard view.</description>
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
