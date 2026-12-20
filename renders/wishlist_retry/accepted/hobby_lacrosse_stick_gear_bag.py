"""Padded sports duffel bag with resting lacrosse stick and helmet (780x340x360mm)."""
import sand3d as s3d

DUFFEL = ("fabric", "#23262C")
ACCENT = ("fabric", "#2A68C8")
SHAFT = ("aluminium", "#C8D0D8")
HEAD = ("fabric", "#F4F4F0")
HELMET = ("plastic", "#F4F4F0")
STEEL = ("steel", "#2A2E34")


def build():
    parts = []
    # Padded duffel bag (620x340x260)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("duffel_bag", 260, 620), *DUFFEL), x=-310, y=0, z=130, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("duffel_end_l", 264, 20), *ACCENT), x=-316, y=0, z=130, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("duffel_end_r", 264, 20), *ACCENT), x=296, y=0, z=130, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("duffel_handle_l", 16, 120, 40), *STEEL), x=-120, y=0, z=256))
    parts.append(s3d.at(s3d.material(s3d.box("duffel_handle_r", 16, 120, 40), *STEEL), x=120, y=0, z=256))
    parts.append(s3d.at(s3d.material(s3d.box("duffel_grip", 256, 24, 20), *DUFFEL), x=0, y=0, z=292))

    # Resting lacrosse stick (shaft + pocket head)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("stick_shaft", 28, 560), *SHAFT), x=-390, y=-145, z=28, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("stick_head", 180, 90, 56), *HEAD), x=200, y=-145, z=10))
    parts.append(s3d.at(s3d.material(s3d.box("stick_pocket", 120, 50, 24), *DUFFEL), x=200, y=-145, z=20))

    # Lacrosse helmet resting beside the bag
    parts.append(s3d.at(s3d.material(s3d.box("helmet_shell", 220, 240, 180), *HELMET), x=-30, y=150, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("helmet_cage", 160, 24, 110), *STEEL), x=-30, y=264, z=20))
    return s3d.assembly("hobby_lacrosse_stick_gear_bag", *parts)
