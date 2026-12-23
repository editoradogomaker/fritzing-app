"""Writes a Fritzing .fzpz. Breadboard SVGs use mm in the viewBox; PCB uses mil."""
import os, re, zipfile
import xml.etree.ElementTree as ET

FONT = "Droid Sans, Arial, sans-serif"
MM_IN = 25.4
K = 1000 / MM_IN  # mm -> mil

def f(v):
    return f"{v:.3f}".rstrip("0").rstrip(".")

def svg(w_in, h_in, viewbox, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w_in:.4f}in" height="{h_in:.4f}in" viewBox="{viewbox}">\n' + "\n".join(body) + "\n</svg>"

def pcb(w_mm, h_mm, conns, silk):
    """conns: [(x_mm, y_mm)] in connector order."""
    s = ['<g id="silkscreen">', f'<rect x="5" y="5" width="{f(w_mm*K-10)}" height="{f(h_mm*K-10)}" fill="none" stroke="#fff" stroke-width="10"/>', *silk,
         '</g>', '<g id="copper1"><g id="copper0">']
    s += [f'<circle id="connector{i}pad" cx="{f(x*K)}" cy="{f(y*K)}" r="30" fill="none" stroke="#F7BD13" stroke-width="18"/>' for i, (x, y) in enumerate(conns)]
    s.append('</g></g>')
    return svg(w_mm / MM_IN, h_mm / MM_IN, f"0 0 {f(w_mm*K)} {f(h_mm*K)}", s)

def write(folder, name, module_id, title, label, tags, description, conns, views):
    """conns: [(name, description, type)]; views: (breadboard_svg, schematic_svg, pcb_svg)."""
    for text, kinds in zip(views, (("pin",), ("pin", "terminal"), ("pad",))):
        ET.fromstring(text)
        for kind in kinds:
            found = sorted(int(n) for n in re.findall(rf'id="connector(\d+){kind}"', text))
            assert found == list(range(len(conns))), (name, kind, found)
    xml = "".join(f"""<connector id='connector{i}' type='{t}' name='{n}'>
<description>{d}</description>
<views>
<breadboardView><p layer='breadboard' svgId='connector{i}pin'/></breadboardView>
<schematicView><p layer='schematic' svgId='connector{i}pin' terminalId='connector{i}terminal'/></schematicView>
<pcbView><p layer='copper0' svgId='connector{i}pad'/><p layer='copper1' svgId='connector{i}pad'/></pcbView>
</views>
</connector>
""" for i, (n, d, t) in enumerate(conns))
    fzp = f"""<?xml version='1.0' encoding='UTF-8'?>
<module fritzingVersion='1.0.8' moduleId='{module_id}'>
<version>1</version>
<author>custom</author>
<title>{title}</title>
<label>{label}</label>
<date>2026-12-23</date>
<tags>{"".join(f"<tag>{t}</tag>" for t in tags)}</tags>
<properties>
<property name='family'>{title}</property>
<property name='pins'>{len(conns)}</property>
</properties>
<description>{description}</description>
<views>
<breadboardView><layers image='breadboard/{name}_breadboard.svg'><layer layerId='breadboard'/></layers></breadboardView>
<schematicView><layers image='schematic/{name}_schematic.svg'><layer layerId='schematic'/></layers></schematicView>
<pcbView><layers image='pcb/{name}_pcb.svg'><layer layerId='copper1'/><layer layerId='silkscreen'/><layer layerId='copper0'/></layers></pcbView>
<iconView><layers image='breadboard/{name}_breadboard.svg'><layer layerId='icon'/></layers></iconView>
</views>
<connectors>
{xml}</connectors>
</module>
"""
    ET.fromstring(fzp.encode())
    out = os.path.join(folder, name + ".fzpz")
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(f"part.{name}.fzp", fzp)
        for view, text in zip(("breadboard", "schematic", "pcb"), views):
            z.writestr(f"svg.{view}.{name}_{view}.svg", text)
    print("wrote", out)
