"""Tripod stand golf bag loaded with drivers, irons, and putter (340x380x1140 mm)."""
import sand3d as s3d

BAG = ("fabric", "#2357A8")
TRIM = ("fabric", "#F4F4F0")
STEEL = ("steel", "#23262C")
CHROME = ("chrome", "#D8DEE6")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    with s3d.facets(8):
        # Tripod stand legs + rubber feet
        for i, (lx, ly) in enumerate([(-110, -90), (110, -90), (0, 130)]):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"stand_leg_{i}", 18, 320), *STEEL), x=lx, y=ly, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"stand_foot_{i}", 34, 24), *RUBBER), x=lx, y=ly, z=0))
        # Main golf bag body + top rim + base
        parts.append(s3d.at(s3d.material(s3d.cylinder("golf_bag_body", 240, 760), *BAG), z=280))
        parts.append(s3d.at(s3d.material(s3d.cylinder("golf_bag_top", 256, 40), *TRIM), z=1040))
        parts.append(s3d.at(s3d.material(s3d.cylinder("golf_bag_base", 248, 40), *STEEL), z=260))
        # Side carry handle + front pocket
        parts.append(s3d.at(s3d.material(s3d.box("bag_handle", 24, 140, 24), *STEEL), x=130, z=680))
        parts.append(s3d.at(s3d.material(s3d.box("bag_pocket", 160, 60, 260), *TRIM), y=-120, z=420))
        # 8 golf club shafts + clubheads
        for i in range(8):
            cx = -80 + (i % 4) * 52
            cy = -40 + (i // 4) * 70
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"club_shaft_{i}", 10, 420), *CHROME), x=cx, y=cy, z=1020))
            parts.append(s3d.at(s3d.material(s3d.box(f"club_head_{i}", 44, 24, 24), *CHROME), x=cx, y=cy, z=1440))
    return s3d.assembly("hobby_golf_bag_stand_clubs", *parts)
