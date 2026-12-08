"""Wrought-iron love-lock wishing tree sculpture with 18 padlocks (780x780x1850 mm)."""
import sand3d as s3d

CONCRETE = ("concrete", "#8A8C8E")
IRON = ("steel", "#262A30")
BRASS = ("brass", "#D4A23E")
RED = ("painted_metal", "#D82238")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("plinth", 780, 120), *CONCRETE))
        parts.append(s3d.at(s3d.material(s3d.cylinder("trunk", 110, 1100), *IRON), z=120))
        parts.append(s3d.at(s3d.material(s3d.sphere("canopy", 560), *IRON), z=1290))
        for i, (lx, ly, lz) in enumerate([(-220, -120, 1420), (200, -160, 1480), (0, 220, 1520), (-180, 160, 1380), (220, 120, 1400), (0, -240, 1460)]):
            parts.append(s3d.at(s3d.material(s3d.box(f"lock_{i}", 48, 24, 56), *(BRASS if i % 2 == 0 else RED)), x=lx, y=ly, z=lz))
    return s3d.assembly("sd_love_gazebo_props_heart_lock_tree_sculpture", *parts)
