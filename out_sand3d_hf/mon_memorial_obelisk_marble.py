"""Tall civic marble memorial obelisk on a 3000x3000 mm footprint (h=9600 mm):
three stepped plaza stairs, chamfered pedestal with four brass plaques and
corner bollards, lofted tapered shaft, gilded pyramidion."""
import sand3d as s3d

CONCRETE = ("concrete", "#9A9A94")
MARBLE = ("marble", "#D8D2C4")
BRASS = ("brass", "#C9963B")

PED_Z, PED_H = 660, 1440
SHAFT_Z, SHAFT_TOP = 2100, 8700


def build():
    parts = []
    for i, (w, z) in enumerate([(3000, 0), (2400, 220), (1800, 440)]):
        step = s3d.at(s3d.box(f"plaza_step_{i}", w, w, 220), z=z)
        parts.append(s3d.material(step, *CONCRETE))

    pedestal = s3d.at(s3d.chamfer(s3d.box("marble_pedestal", 1300, 1300, PED_H), 40), z=PED_Z)
    parts.append(s3d.material(pedestal, *MARBLE))

    for i, (px, py, rz) in enumerate([(0, -660, 0), (0, 660, 0), (-660, 0, 90), (660, 0, 90)]):
        plaque = s3d.at(s3d.box(f"brass_plaque_{i}", 520, 24, 420),
                        rz=rz, x=px, y=py, z=PED_Z + 520)
        parts.append(s3d.material(plaque, *BRASS))

    for i, (px, py) in enumerate([(-560, -560), (560, -560), (-560, 560), (560, 560)]):
        with s3d.facets(8):
            bollard = s3d.cylinder(f"corner_bollard_{i}", 140, 300)
        bollard = s3d.at(bollard, x=px, y=py, z=PED_Z + PED_H)
        parts.append(s3d.material(bollard, *MARBLE))

    shaft = s3d.loft("obelisk_shaft",
                     s3d.at(s3d.rect(960, 960), z=SHAFT_Z),
                     s3d.at(s3d.rect(520, 520), z=SHAFT_TOP))
    parts.append(s3d.material(shaft, *MARBLE))

    with s3d.facets(4):
        tip = s3d.cone("gilded_pyramidion", 735, 900, d2=12)
    tip = s3d.at(tip, rz=45, z=SHAFT_TOP)
    parts.append(s3d.material(tip, *BRASS))

    return s3d.assembly("mon_memorial_obelisk_marble", *parts)
