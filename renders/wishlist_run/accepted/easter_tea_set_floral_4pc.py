"""Floral porcelain spring teapot and two teacups on an oval tray."""
import sand3d as s3d

TRAY = ("ceramic", "#faf7f2")
PINK = ("ceramic", "#f2b8c6")
MINT = ("ceramic", "#b8d8be")
GOLD = ("ceramic", "#d4af37")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.extrude("oval_floral_tray", s3d.ellipse(320, 240), 12), *TRAY), z=0))
        parts.append(s3d.at(s3d.material(s3d.sphere("round_floral_teapot", 150), *TRAY), x=-45, z=12))
        parts.append(s3d.at(s3d.material(s3d.cylinder("teapot_lid", 110, 12), *TRAY), x=-45, z=153))
        parts.append(s3d.at(s3d.material(s3d.sphere("teapot_lid_knob", 24), *GOLD), x=-45, z=165))
        parts.append(s3d.at(s3d.material(s3d.torus("teapot_handle", 90, 16), *TRAY), x=-125, z=75, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cone("teapot_spout", 42, 70, d2=24), *TRAY), x=35, z=75, ry=65))
        parts.append(s3d.at(s3d.material(s3d.cylinder("sugar_bowl", 70, 55), *MINT), x=105, y=45, z=12))
        parts.append(s3d.at(s3d.material(s3d.cylinder("creamer", 65, 65), *PINK), x=105, y=-45, z=12))
        for i, x in enumerate((45, 115)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"scalloped_teacup_{i}", 65, 55), *(PINK if i == 0 else MINT)), x=x, y=-85, z=12))
    return s3d.assembly("easter_tea_set_floral_4pc", *parts)
