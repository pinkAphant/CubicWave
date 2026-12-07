"""Seated winged marble civic griffin sentinel (1080x1520x2120 mm)."""
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 1080, 1520, 2120
PLINTH_H = 580
MARBLE = ("marble", "#E5E0D5")
MARBLE_SHADE = ("marble", "#C9C3B8")
CONCRETE = ("concrete", "#85827C")
BRASS = ("brass", "#C99B45")


def build():
    foot = s3d.chamfer(s3d.at(s3d.box("griffin_pedestal_foot", WIDTH, DEPTH, 100), z=0), 20)
    shaft = s3d.chamfer(s3d.at(s3d.box("griffin_pedestal_shaft", 960, 1400, 400), z=100), 16)
    cap = s3d.chamfer(s3d.at(s3d.box("griffin_pedestal_cap", WIDTH, DEPTH, 80), z=500), 14)
    parts = [s3d.material(foot, *CONCRETE), s3d.material(shaft, *MARBLE_SHADE),
             s3d.material(cap, *MARBLE)]

    with s3d.facets(8):
        haunch = s3d.at(s3d.sphere("lion_hindquarters", 560), y=230, z=PLINTH_H)
        chest = s3d.loft("upright_muscular_chest",
                         s3d.at(s3d.ellipse(500, 460), y=-30, z=650),
                         s3d.at(s3d.ellipse(430, 370), y=-100, z=970),
                         s3d.at(s3d.ellipse(310, 300), y=-120, z=1290))
        head = s3d.chamfer(s3d.at(s3d.box("faceted_eagle_head", 390, 370, 350), y=-150, z=1230), 45)
        beak = s3d.at(s3d.wedge("sharp_hooked_beak", 170, 230, 180), y=-410, z=1290, rx=180)
        crest_l = s3d.at(s3d.wedge("swept_ear_crest_l", 100, 180, 300), x=-130, y=-40, z=1480, rx=-20)
        crest_r = s3d.at(s3d.wedge("swept_ear_crest_r", 100, 180, 300), x=130, y=-40, z=1480, rx=-20)
        leg_l = s3d.at(s3d.cylinder("griffin_foreleg_l", 130, 590), x=-155, y=-350, z=590)
        leg_r = s3d.at(s3d.cylinder("griffin_foreleg_r", 130, 590), x=155, y=-350, z=590)
        paw_l = s3d.at(s3d.sphere("griffin_talon_paw_l", 190), x=-155, y=-390, z=580)
        paw_r = s3d.at(s3d.sphere("griffin_talon_paw_r", 190), x=155, y=-390, z=580)
        tail = s3d.wire("tufted_tail_curl", [(210, 390, 710), (390, 450, 650),
                                             (450, 260, 620), (360, 80, 640), (270, 130, 700)], 70)
        tuft = s3d.at(s3d.cone("lion_tail_tuft", 130, 180, d2=30), x=270, y=130, z=650, ry=-35)
    parts += [s3d.material(p, *MARBLE) for p in
              (haunch, chest, head, beak, crest_l, crest_r, leg_l, leg_r, paw_l, paw_r, tail, tuft)]

    wing_profile = [(0, 0), (180, 40), (500, 1220), (410, 1260),
                    (120, 720), (-50, 100)]
    right = s3d.at(s3d.extrude("right_swept_wing", s3d.poly(wing_profile, chamfer=8), 90),
                   x=20, y=220, z=860, rx=90)
    left = s3d.transform(s3d.copy(right), mirror="x")
    parts += [s3d.material(right, *MARBLE), s3d.material(left, *MARBLE)]
    feather_profile = [(30, 80), (120, 100), (385, 1000), (300, 890), (80, 340)]
    feather_r = s3d.at(s3d.extrude("layered_wing_feather_r", s3d.poly(feather_profile), 24),
                       x=20, y=100, z=860, rx=90)
    feather_l = s3d.transform(s3d.copy(feather_r), mirror="x")
    parts += [s3d.material(feather_r, *MARBLE_SHADE), s3d.material(feather_l, *MARBLE_SHADE)]

    plaque_profile = [(-230, 200), (230, 200), (230, -40), (0, -220), (-230, -40)]
    plaque = s3d.at(s3d.extrude("recessed_brass_civic_shield", s3d.poly(plaque_profile, chamfer=16), 30),
                    y=-400, z=890, rx=90)
    inset = s3d.at(s3d.box("shield_recess_cutter", 310, 40, 190), y=-425, z=960)
    plaque = s3d.cut(plaque, inset)
    parts.append(s3d.material(plaque, *BRASS))
    return s3d.assembly("statue_marble_griffin_sentinel", *parts)
