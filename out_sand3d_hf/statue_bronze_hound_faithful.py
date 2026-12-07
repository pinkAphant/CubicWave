"""Loyal bronze hound memorial statue on two-tier pedestal (820x1080x1460 mm)."""
import sand3d as s3d

CONCRETE = ("concrete", "#8A8580")
MARBLE = ("marble", "#DDD6C8")
COPPER = ("copper", "#7A5A38")
BRASS = ("brass", "#D8A84E")


def build():
    tier1 = s3d.chamfer(s3d.at(s3d.box("pedestal_low", 820, 1080, 300), z=0), 16)
    tier2 = s3d.chamfer(s3d.at(s3d.box("pedestal_high", 700, 960, 280), z=300), 12)
    plaque = s3d.at(s3d.box("brass_plaque", 280, 14, 160), y=-486, z=360)

    with s3d.facets(12):
        haunch = s3d.at(s3d.box("hound_haunch", 440, 500, 380), y=170, z=580)
        chest = s3d.at(s3d.box("hound_chest", 400, 360, 560), y=-120, z=576)
        ruff = s3d.at(s3d.wedge("hound_chest_ruff", 300, 160, 400), y=-330, z=600)
        head = s3d.at(s3d.box("hound_head", 300, 340, 280), y=-220, z=1120)
        snout = s3d.at(s3d.box("hound_snout", 170, 200, 130), y=-440, z=1160)
        ear_l = s3d.at(s3d.wedge("hound_ear_l", 100, 70, 80), x=-90, y=-200, z=1380)
        ear_r = s3d.at(s3d.wedge("hound_ear_r", 100, 70, 80), x=90, y=-200, z=1380)
        leg_l = s3d.at(s3d.box("hound_leg", 110, 110, 480), x=-130, y=-320, z=572)
        leg_r = s3d.at(s3d.box("hound_leg", 110, 110, 480), x=130, y=-320, z=572)
        paw_l = s3d.at(s3d.box("hound_paw", 130, 210, 90), x=-130, y=-360, z=580)
        paw_r = s3d.at(s3d.box("hound_paw", 130, 210, 90), x=130, y=-360, z=580)
        tail = s3d.at(s3d.torus("hound_tail_curl", 240, 80), x=200, y=320, z=620, ry=90)

    dog = [s3d.material(p, *COPPER) for p in
           (haunch, chest, ruff, head, snout, ear_l, ear_r, leg_l, leg_r,
            paw_l, paw_r, tail)]

    return s3d.assembly("statue_bronze_hound_faithful",
                        s3d.material(tier1, *CONCRETE), s3d.material(tier2, *MARBLE),
                        s3d.material(plaque, *BRASS), *dog)
