"""Chunky grey park squirrel sitting upright holding a faceted acorn at z=0 (140x290x240mm)."""
import sand3d as s3d

GREY = ("fabric", "#8A8A88")
CREAM = ("velvet", "#E8E0CC")
WALNUT = ("walnut", "#6B4426")
EYE = ("glossy_plastic", "#141414")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"hind_foot_{sx}", 30, 68, 20), *GREY), x=sx * 32, y=28, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"haunch_{sx}", 80, 55), *GREY), x=sx * 30, y=-5, z=(14 if sx<0 else 18)))
            parts.append(s3d.at(s3d.material(s3d.cone(f"perk_ear_{sx}", 18, 24), *GREY), x=sx * 20, y=12, z=200))
            parts.append(s3d.at(s3d.material(s3d.box(f"eye_{sx}", 9, 9, 9), *EYE), x=sx * 18, y=62, z=184))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"forepaw_{sx}", 14, 26), *GREY), x=sx * 16, y=60, z=158, rx=-25))
        torso = s3d.at(s3d.material(s3d.cone("hunched_torso", 92, 100, d2=66), *GREY), y=8, z=62)
        belly = s3d.at(s3d.material(s3d.box("cream_belly", 52, 18, 70), *CREAM), y=55, z=90)
        head = s3d.at(s3d.material(s3d.cylinder("blunt_head", 74, 55), *GREY), x=-27.5, y=32, z=172, ry=90)
        acorn = s3d.at(s3d.material(s3d.cylinder("acorn_nut", 30, 24), *WALNUT), y=76, z=156)
        acorn_cap = s3d.at(s3d.material(s3d.cone("acorn_cap", 30, 10), *WALNUT), y=76, z=180)
        tail1 = s3d.at(s3d.material(s3d.cylinder("tail_base", 52, 85), *GREY), y=-40, z=85, rx=70)
        tail2 = s3d.at(s3d.material(s3d.cylinder("tail_mid", 60, 95), *GREY), y=-125, z=120, rx=-15)
        tail3 = s3d.at(s3d.material(s3d.cone("tail_plume", 70, 68), *GREY), y=-165, z=173)
    parts += [torso, belly, head, acorn, acorn_cap, tail1, tail2, tail3]
    return s3d.assembly("wild_squirrel_perched", *parts)
