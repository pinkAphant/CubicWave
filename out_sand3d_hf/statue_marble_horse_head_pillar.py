"""Architectural gatepost marble horse-head pillar finial (680x780x1720 mm)."""
import sand3d as s3d

CONCRETE = ("concrete", "#8A8580")
MARBLE = ("marble", "#E4DFD4")
BRASS = ("brass", "#D8A84E")


def build():
    pier = s3d.join(
        s3d.chamfer(s3d.at(s3d.box("pier_base", 680, 774, 160), z=0), 14),
        s3d.chamfer(s3d.at(s3d.box("pier_shaft", 640, 640, 760), z=160), 10),
    )
    pier = s3d.material(pier, *CONCRETE)
    cap = s3d.join(
        s3d.chamfer(s3d.at(s3d.box("pier_cap", 680, 680, 80), z=920), 10),
        s3d.at(s3d.box("cap_molding", 620, 620, 80), z=1000),
    )
    cap = s3d.material(cap, *MARBLE)

    with s3d.facets(10):
        neck = s3d.at(s3d.wedge("horse_neck", 260, 460, 420), y=30, z=1080)
        head = s3d.chamfer(s3d.at(s3d.box("horse_head", 220, 360, 190), y=-120, z=1420, rx=-18), 16)
        muzzle = s3d.chamfer(s3d.at(s3d.box("horse_muzzle", 150, 190, 140), y=-260, z=1360, rx=-18), 12)
        crest = s3d.at(s3d.box("horse_crest", 60, 300, 110), y=60, z=1498, rx=24)
        ear_l = s3d.at(s3d.cone("horse_ear", 70, 130), x=-70, y=-40, z=1590)
        ear_r = s3d.at(s3d.cone("horse_ear", 70, 130), x=70, y=-40, z=1590)
    horse = [s3d.material(p, *MARBLE) for p in (neck, head, muzzle, crest, ear_l, ear_r)]
    with s3d.facets(10):
        ring = s3d.material(s3d.at(s3d.torus("hitch_ring", 130, 22), y=-371, z=100, rx=90), *BRASS)

    return s3d.assembly("statue_marble_horse_head_pillar", pier, cap, ring, *horse)
