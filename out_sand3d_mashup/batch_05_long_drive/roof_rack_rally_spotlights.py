"""Desert rally roof basket fitted with four front round spotlights and a side red jack (1260x1140x295 mm)."""
import sand3d as s3d

RACK = ("painted_metal", "#282B2E")
CHROME = ("chrome", "#D0D6DC")
LIGHT = ("light", "#FFF0B8")
JACK_RED = ("painted_metal", "#B82A24")


def build():
    parts = []
    for sx in (-580, 580):
        for sy in (-420, 420):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 24, 28, 95), *RACK), x=sx, y=sy, z=0))
    for rz in (95, 175):
        parts.append(s3d.at(s3d.material(s3d.box(f"rf_{rz}", 1200, 20, 20), *RACK), y=-540, z=rz))
        parts.append(s3d.at(s3d.material(s3d.box(f"rb_{rz}", 1200, 20, 20), *RACK), y=540, z=rz))
        parts.append(s3d.at(s3d.material(s3d.box(f"rl_{rz}", 20, 1100, 20), *RACK), x=-590, z=rz))
        parts.append(s3d.at(s3d.material(s3d.box(f"rr_{rz}", 20, 1100, 20), *RACK), x=590, z=rz))
    for cy in (-360, 0, 360):
        parts.append(s3d.at(s3d.material(s3d.box(f"cross_{cy}", 1180, 20, 14), *RACK), y=cy, z=95))
    # Four front round rally spotlights
    with s3d.facets(16):
        for lx in (-390, -130, 130, 390):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"lamp_h_{lx}", 140, 75), *CHROME), x=lx, y=-520, z=225, rx=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"lamp_l_{lx}", 126, 12), *LIGHT), x=lx, y=-590, z=225, rx=90))
    # Side-mounted red Hi-Lift jack bar
    parts.append(s3d.at(s3d.material(s3d.box("jack_rail", 38, 1060, 56), *JACK_RED), x=625, z=125))
    parts.append(s3d.at(s3d.material(s3d.box("jack_foot", 90, 60, 16), *RACK), x=625, y=540, z=145))
    asm = s3d.assembly("roof_rack_rally_spotlights", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
