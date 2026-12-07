"""Oversized gritty city alley rat mid-scurry (110x340x105 mm).

Hunched brownish-grey 8-facet oval body crouched low over four splayed pink-tan feet
at z=0, pointed wedge snout with pink nose and dark bead eyes, chunky round ears, and
a tapered segmented tail extending along -Y.
"""
import sand3d as s3d

FUR = ("velvet", "#6E6259")
FUR_DARK = ("leather", "#54493F")
SKIN = ("plastic", "#C99A8C")
NOSE = ("glossy_plastic", "#D98C8C")
EYE = ("glossy_plastic", "#141414")


def build():
    with s3d.facets(8):
        body = s3d.loft("rat_body",
                        s3d.at(s3d.ellipse(64, 130), y=-30, z=12),
                        s3d.at(s3d.ellipse(104, 210), y=0, z=52),
                        s3d.at(s3d.ellipse(66, 140), y=24, z=105))
        snout = s3d.cone("snout", 58, 78, d2=16)
    snout = snout  # keep
    body = s3d.material(body, *FUR)
    snout = s3d.at(s3d.material(snout, *FUR_DARK), y=88, z=50, rx=-90)
    nose = s3d.at(s3d.material(s3d.box("nose_tip", 16, 16, 14), *NOSE), y=161, z=42)

    eye_l = s3d.at(s3d.material(s3d.box("eye", 14, 14, 14), *EYE), x=-20, y=108, z=58)
    eye_r = s3d.at(s3d.material(s3d.box("eye", 14, 14, 14), *EYE), x=20, y=108, z=58)

    ears = []
    for sx in (-1, 1):
        with s3d.facets(4):
            ear = s3d.cylinder("ear", 42, 14)
        ears.append(s3d.at(s3d.material(ear, *SKIN),
                           x=sx * 20, y=84, z=63, rx=90, rz=sx * -10))

    feet = []
    for i, (fx, fy, fa) in enumerate(((-37, 56, -15), (37, 60, 15),
                                      (-37, -58, -20), (37, -54, 20))):
        feet.append(s3d.at(s3d.material(s3d.box(f"foot_{i}", 26, 36, 40), *SKIN),
                           x=fx, y=fy, z=0, rz=fa))

    tail_segs = []
    for i, (tx, ty, ta, tl, td) in enumerate(((0, -88, 5, 36, 16), (3, -124, -20, 26, 14),
                                              (-6, -148, 25, 22, 12))):
        with s3d.facets(4):
            seg = s3d.cylinder(f"tail_seg_{i}", td, tl)
        tail_segs.append(s3d.at(s3d.material(seg, *SKIN),
                                x=tx, y=ty, z=10, rx=90, rz=ta))

    return s3d.assembly("wild_alley_rat_scurrying",
                        body, snout, nose, eye_l, eye_r, *ears,
                        *feet, *tail_segs)
