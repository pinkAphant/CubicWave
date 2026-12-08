"""Glowing Mushroom Terrarium Case 640x420x560 mm seated at z=0."""
import sand3d as s3d

BRASS = ("brass", "#C89844")
GLASS = ("glass", "#D8F2F8")
SOIL = ("soil", "#483628")
MOSS = ("moss", "#4A7C3A")
GLOW = ("light", "#68E8FF")


def build():
    parts = []
    # Brass base tray 640 x 420 x 40
    parts.append(s3d.at(s3d.material(s3d.box("terrarium_base", 640, 420, 40), *BRASS), z=0))
    # Soil bed & moss patches inside
    parts.append(s3d.at(s3d.material(s3d.box("soil_bed", 600, 380, 60), *SOIL), z=40))
    with s3d.facets(8):
        for i, (mx, my) in enumerate(((-180, -80), (0, 60), (180, -40), (-80, 100))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"moss_patch_{i}", 120, 20), *MOSS), x=mx, y=my, z=100))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"glow_stem_{i}", 28, 120), *GLOW), x=mx, y=my, z=120))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"glow_cap_{i}", 90), *GLOW), x=mx, y=my, z=220))
    # Glass walls (4 panes) & pitched brass roof frame to z=560
    parts.append(s3d.at(s3d.material(s3d.box("glass_front", 620, 12, 280), *GLASS), y=-200, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("glass_back", 620, 12, 280), *GLASS), y=200, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("glass_left", 12, 380, 280), *GLASS), x=-310, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("glass_right", 12, 380, 280), *GLASS), x=310, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("roof_ridge", 640, 40, 240), *BRASS), z=320))
    return s3d.assembly("apothecary_mushroom_terrarium", *parts)
