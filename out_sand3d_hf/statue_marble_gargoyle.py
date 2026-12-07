"""Crouched horned marble gargoyle on a corbelled ledge (960x1180x1320 mm)."""
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 960, 1180, 1320
PLINTH_H = 320
MARBLE = ("marble", "#D8D3C9")
MARBLE_DARK = ("marble", "#BDB8AF")
CONCRETE = ("concrete", "#777873")


def build():
    base = s3d.chamfer(s3d.at(s3d.box("coping_plinth_base", 840, 980, 110), z=0), 18)
    corbel = s3d.chamfer(s3d.at(s3d.box("corbelled_plinth_step", 760, 900, 110), z=110), 20)
    coping = s3d.chamfer(s3d.at(s3d.box("marble_roof_coping", 840, 980, 100), z=220), 14)
    parts = [s3d.material(base, *CONCRETE), s3d.material(corbel, *CONCRETE),
             s3d.material(coping, *MARBLE_DARK)]

    with s3d.facets(8):
        body = s3d.loft("hunched_muscular_body",
                        s3d.at(s3d.ellipse(570, 500), y=100, z=360),
                        s3d.at(s3d.ellipse(600, 520), y=10, z=610),
                        s3d.at(s3d.ellipse(410, 370), y=-130, z=900))
        haunch_l = s3d.at(s3d.sphere("crouched_haunch_l", 390), x=-220, y=170, z=350)
        haunch_r = s3d.at(s3d.sphere("crouched_haunch_r", 390), x=220, y=170, z=350)
        head = s3d.chamfer(s3d.at(s3d.box("snarling_boxy_head", 410, 360, 290), y=-240, z=820), 35)
        jaw = s3d.chamfer(s3d.at(s3d.box("protruding_snarling_jaw", 340, 250, 130), y=-390, z=790), 18)
        mouth_cut = s3d.at(s3d.box("snarl_mouth_cutter", 250, 60, 38), y=-515, z=850)
        jaw = s3d.cut(jaw, mouth_cut)
        horn_l = s3d.at(s3d.cone("swept_back_horn_l", 130, 390, d2=18), x=-145, y=-100, z=930, rx=-28)
        horn_r = s3d.at(s3d.cone("swept_back_horn_r", 130, 390, d2=18), x=145, y=-100, z=930, rx=-28)
        foreleg_l = s3d.at(s3d.cylinder("clenched_foreleg_l", 140, 400), x=-170, y=-290, z=360, rx=-16)
        foreleg_r = s3d.at(s3d.cylinder("clenched_foreleg_r", 140, 400), x=170, y=-290, z=360, rx=-16)
        paw_l = s3d.chamfer(s3d.at(s3d.box("clawed_forepaw_l", 210, 270, 110), x=-170, y=-455, z=320), 22)
        paw_r = s3d.chamfer(s3d.at(s3d.box("clawed_forepaw_r", 210, 270, 110), x=170, y=-455, z=320), 22)
        tail = s3d.wire("barbed_tail_wrap", [(-250, 270, 480), (-420, 400, 390),
                                             (-390, 500, 350), (0, 560, 350),
                                             (390, 500, 390), (430, 300, 470)], 60)
        barb = s3d.at(s3d.cone("tail_barb", 130, 210, d2=12), x=430, y=300, z=420, ry=-35)
    parts += [s3d.material(p, *MARBLE) for p in
              (body, haunch_l, haunch_r, head, jaw, horn_l, horn_r,
               foreleg_l, foreleg_r, paw_l, paw_r, tail, barb)]

    wing_pts = [(0, 0), (170, 150), (390, 710), (310, 570),
                (430, 760), (300, 720), (180, 410), (90, 470), (40, 160)]
    wing_r = s3d.at(s3d.extrude("jagged_folded_bat_wing_r", s3d.poly(wing_pts), 70),
                    x=50, y=250, z=560, rx=90)
    wing_l = s3d.transform(s3d.copy(wing_r), mirror="x")
    parts += [s3d.material(wing_r, *MARBLE_DARK), s3d.material(wing_l, *MARBLE_DARK)]
    rib_r = s3d.wire("bat_wing_finger_r", [(140, 170, 700), (250, 170, 960), (460, 170, 1310)], 34)
    rib_l = s3d.transform(s3d.copy(rib_r), mirror="x")
    parts += [s3d.material(rib_r, *MARBLE), s3d.material(rib_l, *MARBLE)]
    return s3d.assembly("statue_marble_gargoyle", *parts)
