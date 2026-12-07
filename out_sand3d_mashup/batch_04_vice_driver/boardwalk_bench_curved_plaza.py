"""Curved segmented concrete-and-teak plaza bench (2200x780x480mm)."""
import sand3d as s3d

PRI = ("concrete", "#D6CFC2")
SEC = ("oak", "#9A6338")
ACC = ("painted_metal", "#38B6FF")


def build():
    parts = []
    # Three-segment angled arc plaza bench
    parts.append(s3d.at(s3d.material(s3d.box("leg_1", 240, 440, 360), *PRI), x=-740, y=120, rz=22))
    parts.append(s3d.at(s3d.material(s3d.box("seat_2", 780, 500, 90), *SEC), x=-740, y=120, z=360, rz=22))
    parts.append(s3d.material(s3d.box("leg_3", 240, 440, 360), *PRI))
    parts.append(s3d.at(s3d.material(s3d.box("seat_4", 780, 500, 90), *SEC), z=360))
    parts.append(s3d.at(s3d.material(s3d.box("leg_5", 240, 440, 360), *PRI), x=740, y=120, rz=-22))
    parts.append(s3d.at(s3d.material(s3d.box("seat_6", 780, 500, 90), *SEC), x=740, y=120, z=360, rz=-22))
    return s3d.assembly("boardwalk_bench_curved_plaza", *parts)
