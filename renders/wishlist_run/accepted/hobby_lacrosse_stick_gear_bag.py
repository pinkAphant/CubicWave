"""Padded sports duffel bag with resting lacrosse stick and helmet (780x340x360 mm)."""
import sand3d as s3d

BAG = ("fabric", "#23262C")
ACC = ("fabric", "#2A68C8")
SHAFT = ("aluminium", "#C8D0D8")
HEAD = ("fabric", "#F4F4F0")
HELMET = ("plastic", "#F4F4F0")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("duffel_body", 780, 340, 260), *BAG), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("duffel_top", 740, 300, 100), *ACC), z=260))
    parts.append(s3d.at(s3d.material(s3d.box("stick_shaft", 24, 24, 720), *SHAFT), x=-220, y=-190, z=20, rx=-12))
    parts.append(s3d.at(s3d.material(s3d.box("stick_head", 140, 36, 220), *HEAD), x=-220, y=-190, z=700))
    parts.append(s3d.at(s3d.material(s3d.box("helmet_dome", 240, 280, 200), *HELMET), x=240, y=-20, z=260))
    return s3d.assembly("hobby_lacrosse_stick_gear_bag", *parts)
