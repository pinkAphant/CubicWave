"""L-shaped sofa sectional with right-side (+X) chaise lounge 2600x1650x840mm.

Front at -Y, back at +Y, floor z=0. Oak block legs, main sofa deck
(2560x880x180) along +Y back joined to right chaise extension (880x770x180)
projecting toward -Y on +X side; square arms, full back frame (z=90..840),
two seat cushions, long right chaise cushion, three plush back cushions.
"""
import sand3d as s3d

FABRIC_BODY = ("fabric", "#C7BEB0")
FABRIC_SEAT = ("fabric", "#D4CBBF")
OAK = ("oak", "#9C7248")


def build():
    parts = []
    # oak block legs 60x60x90 (z=0..90, embed 4 into deck base z=86)
    for i, (lx, ly) in enumerate(((-1225, 0), (1225, 0), (-1225, 740),
                                  (1225, 740), (1225, -700))):
        parts.append(s3d.material(
            s3d.at(s3d.box("block_leg_%d" % i, 60, 60, 90), x=lx, y=ly, z=0),
            *OAK))
    # main sofa deck 2560x880x180, y -55..825, z=86..266
    parts.append(s3d.material(
        s3d.at(s3d.box("main_sofa_deck", 2560, 880, 180), y=385, z=86),
        *FABRIC_BODY))
    # right chaise extension 880x770x180, y -825..-55, z=88..272
    parts.append(s3d.material(
        s3d.at(s3d.box("chaise_extension", 880, 770, 180), x=860, y=-440,
               z=88), *FABRIC_BODY))
    # left/right square arms 150 wide, z=82..612, y -51..821, x to +/-1300
    for i, sx in enumerate((-1225, 1225)):
        parts.append(s3d.material(
            s3d.at(s3d.box("square_arm_%d" % i, 150, 872, 530), x=sx, y=385,
                   z=82), *FABRIC_BODY))
    # full back frame 2300x180x750, y 641..821, z=90..840
    parts.append(s3d.material(
        s3d.at(s3d.box("back_frame", 2300, 180, 750), y=731, z=90),
        *FABRIC_BODY))
    # two seat cushions 720x680x160 (top z=422)
    for i, sx in enumerate((-370, 370)):
        with s3d.facets(8):
            parts.append(s3d.material(
                s3d.chamfer(
                    s3d.at(s3d.box("seat_cushion_%d" % i, 720, 680, 160),
                           x=sx, y=160, z=262), 20),
                *FABRIC_SEAT))
    # long right chaise cushion 780x1450x160, x 470..1250, y -825..625
    with s3d.facets(8):
        parts.append(s3d.material(
            s3d.chamfer(
                s3d.at(s3d.box("chaise_cushion", 780, 1450, 160),
                       x=860, y=-100, z=258), 20),
            *FABRIC_SEAT))
    # three plush back cushions 700x180x400 leaning on back frame front
    for i, bx in enumerate((-760, 0, 760)):
        with s3d.facets(8):
            parts.append(s3d.material(
                s3d.chamfer(
                    s3d.at(s3d.box("back_cushion_%d" % i, 700, 180, 400),
                           x=bx, y=556, z=420), 25),
                *FABRIC_SEAT))
    return s3d.assembly("sectional_l_right_chaise", *parts)
