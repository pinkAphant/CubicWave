"""Stout horned great owl perched upright at z=0 (240x260x440mm)."""
import sand3d as s3d

BROWN = ("walnut", "#5E4026")
CREAM = ("birch", "#E4D6B4")
DARK = ("leather", "#2E2118")
AMBER = ("glossy_plastic", "#F0A828")
BEAK = ("glossy_plastic", "#3A3430")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"leg_{sx}", 50, 60), *BROWN), x=sx * 55, y=0, z=0))
            parts.append(s3d.at(s3d.material(s3d.box(f"wing_{sx}", 42, 150, 175), *BROWN), x=sx * 99, y=-5, z=75))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"facial_disc_{sx}", 95, 14), *CREAM), x=(-52 if sx<0 else 38), y=75, z=305, ry=90))
            parts.append(s3d.at(s3d.material(s3d.box(f"amber_eye_{sx}", 22, 20, 18), *AMBER), x=sx * 45, y=120, z=305))
            parts.append(s3d.at(s3d.material(s3d.wedge(f"ear_tuft_{sx}", 44, 40, 90), *DARK), x=sx * 62, y=0, z=350))
        torso = s3d.at(s3d.material(s3d.cylinder("barrel_torso", 235, 200), *BROWN), z=60)
        breast = s3d.at(s3d.material(s3d.box("cream_breast", 120, 30, 130), *CREAM), y=115, z=110)
        tail = s3d.at(s3d.material(s3d.box("tail_wedge", 88, 80, 45), *BROWN), y=-90, z=70)
        head = s3d.at(s3d.material(s3d.cylinder("blocky_head", 190, 95), *BROWN), y=10, z=255)
        beak = s3d.at(s3d.material(s3d.cone("hooked_beak", 26, 30), *BEAK), y=100, z=300, rx=-90)
    parts += [torso, breast, tail, head, beak]
    return s3d.assembly("wild_owl_perched", *parts)
