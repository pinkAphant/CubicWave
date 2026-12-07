"""Regal seated Egyptian-inspired marble guardian cat (840x1180x1860 mm)."""
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 840, 1180, 1860
PLINTH_H = 520
CONCRETE = ("concrete", "#83817B")
MARBLE = ("marble", "#E5E0D5")
MARBLE_SHADE = ("marble", "#C8C2B8")
BRASS = ("brass", "#D2A74D")


def build():
    foot = s3d.chamfer(s3d.at(s3d.box("cat_pedestal_foot", WIDTH, DEPTH, 100), z=0), 18)
    shaft = s3d.chamfer(s3d.at(s3d.box("cat_pedestal_shaft", 760, 1100, 340), z=100), 16)
    cap = s3d.chamfer(s3d.at(s3d.box("cat_pedestal_chamfered_cap", WIDTH, DEPTH, 80), z=440), 18)
    parts = [s3d.material(foot, *CONCRETE), s3d.material(shaft, *MARBLE_SHADE),
             s3d.material(cap, *MARBLE)]
    with s3d.facets(8):
        haunches = s3d.loft("broad_seated_haunches",
                            s3d.at(s3d.ellipse(590, 650), y=100, z=520),
                            s3d.at(s3d.ellipse(560, 580), y=100, z=760),
                            s3d.at(s3d.ellipse(390, 430), y=60, z=1080))
        chest = s3d.loft("upright_sleek_cat_chest",
                         s3d.at(s3d.ellipse(390, 400), y=-30, z=850),
                         s3d.at(s3d.ellipse(300, 330), y=-80, z=1240),
                         s3d.at(s3d.ellipse(230, 260), y=-90, z=1480))
        neck = s3d.at(s3d.cylinder("proud_upright_neck", 250, 260), y=-90, z=1370)
        head = s3d.chamfer(s3d.at(s3d.box("proud_cat_head", 390, 350, 300), y=-110, z=1500), 55)
        muzzle = s3d.at(s3d.wedge("triangular_wedge_muzzle", 230, 190, 130), y=-320, z=1510, rx=180)
        ear_l = s3d.at(s3d.cone("tall_pointed_ear_l", 190, 280, d2=12), x=-120, y=-70, z=1580)
        ear_r = s3d.at(s3d.cone("tall_pointed_ear_r", 190, 280, d2=12), x=120, y=-70, z=1580)
        foreleg_l = s3d.at(s3d.cylinder("straight_vertical_foreleg_l", 130, 690), x=-105, y=-230, z=516)
        foreleg_r = s3d.at(s3d.cylinder("straight_vertical_foreleg_r", 130, 690), x=105, y=-230, z=516)
        paw_l = s3d.chamfer(s3d.at(s3d.box("neat_front_paw_l", 170, 260, 100), x=-105, y=-270, z=512), 24)
        paw_r = s3d.chamfer(s3d.at(s3d.box("neat_front_paw_r", 170, 260, 100), x=105, y=-270, z=512), 24)
        tail = s3d.wire("thick_tail_right_flank", [(260, 280, 760), (350, 250, 620),
                                                   (365, 80, 565), (330, -180, 555),
                                                   (240, -350, 560)], 90)
        collar = s3d.at(s3d.tube("thin_gilded_collar_band", 282, 250, 42), y=-90, z=1440)
    parts += [s3d.material(p, *MARBLE) for p in
              (haunches, chest, neck, head, muzzle, ear_l, ear_r,
               foreleg_l, foreleg_r, paw_l, paw_r, tail)]
    parts.append(s3d.material(collar, *BRASS))
    return s3d.assembly("statue_marble_cat_guardian", *parts)
