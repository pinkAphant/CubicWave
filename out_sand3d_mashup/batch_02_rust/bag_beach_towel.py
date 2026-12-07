"""Woven striped beach towel respawn mat with folded neck roll 940x2020x140 mm."""
import sand3d as s3d

BAG = ("fabric", "#3A88A8")
STRIPE = ("fabric", "#E6B84C")
PILLOW = ("fabric", "#D4523C")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("bag_body", 900, 1860, 90), *BAG), y=-40, z=0))
    for sy in (-520, 0, 520):
        parts.append(s3d.at(s3d.material(s3d.box(f"stripe_{sy}", 900, 140, 14), *STRIPE), y=sy, z=90))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pillow_roll", 160, 840), *PILLOW), x=-420, y=830, z=110, ry=90))
    return s3d.assembly("bag_beach_towel", *parts)
