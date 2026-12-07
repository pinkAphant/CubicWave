"""Honest blunt-faceted low-poly perched songbird (robin/sparrow) at z=0 (110x190x150mm)."""
import sand3d as s3d

RUST = ("fabric", "#B5542E")
SLATE = ("leather", "#5A4A3C")
TAN = ("birch", "#C89858")
BEAK = ("glossy_plastic", "#E8C038")
EYE = ("glossy_plastic", "#141414")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"splayed_foot_{sx}", 26, 38, 10), *TAN), x=sx * 22, y=5, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"stick_leg_{sx}", 12, 42), *TAN), x=sx * 22, y=3, z=4))
            parts.append(s3d.at(s3d.material(s3d.wedge(f"wing_wedge_{sx}", 12, 68, 40), *SLATE), x=sx * 49, y=-10, z=82))
            parts.append(s3d.at(s3d.material(s3d.box(f"bead_eye_{sx}", 8, 8, 8), *EYE), x=sx * 14, y=52, z=134))
        body = s3d.at(s3d.material(s3d.cylinder("tilted_torso", 90, 88), *SLATE), y=-8, z=40)
        breast = s3d.at(s3d.material(s3d.box("rust_breast", 56, 18, 58), *RUST), y=34, z=62)
        head = s3d.at(s3d.material(s3d.cylinder("round_head", 60, 48), *SLATE), x=-24, y=27, z=120, ry=90)
        beak = s3d.at(s3d.material(s3d.wedge("yellow_beak", 12, 12, 33), *BEAK), y=51, z=130, rx=-90)
        tail = s3d.at(s3d.material(s3d.box("tail_wedge", 40, 62, 9), *SLATE), y=-74.5, z=100, rx=25)
    parts += [body, breast, head, beak, tail]
    return s3d.assembly("wild_songbird_perched", *parts)
