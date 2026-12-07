"""Standing park-path mallard duck mid-waddle at z=0 (230x480x340 mm).

Two bright-orange webbed triangular feet set asymmetrically on short legs, plump
boat-shaped grey-brown body with folded blue-accented wing patches, white collar,
emerald faceted head, and flat yellow bill.
"""
import sand3d as s3d

ORANGE = ("plastic", "#E8862E")
FLANK = ("fabric", "#8B8378")
WING = ("leather", "#5A6470")
BLUE = ("glossy_plastic", "#3A5FA0")
WHITE = ("ceramic", "#F2F2EC")
GREEN = ("leaf", "#1E6B3C")
BILL = ("plastic", "#E8C22E")
EYE = ("glossy_plastic", "#101012")


def build():
    parts = []

    foot_profile = s3d.poly([(0, 0), (-48, 84), (48, 84)])
    foot_l = s3d.extrude("webbed_foot", foot_profile, 18)
    parts.append(s3d.at(s3d.material(foot_l, *ORANGE), x=-42, y=-10, z=0, rz=12))
    foot_r = s3d.extrude("webbed_foot", s3d.poly([(0, 0), (-48, 84), (48, 84)]), 18)
    parts.append(s3d.at(s3d.material(foot_r, *ORANGE), x=49, y=-78, z=0, rz=-20))

    with s3d.facets(6):
        leg_l = s3d.cylinder("leg", 26, 62)
        leg_r = s3d.cylinder("leg", 26, 62)
    parts.append(s3d.at(s3d.material(leg_l, *ORANGE), x=-40, y=6, z=16))
    parts.append(s3d.at(s3d.material(leg_r, *ORANGE), x=47, y=-58, z=16))

    with s3d.facets(6):
        body = s3d.loft("duck_body",
                        s3d.at(s3d.ellipse(140, 300), y=-20, z=72),
                        s3d.at(s3d.ellipse(210, 440), y=-15, z=150),
                        s3d.at(s3d.ellipse(150, 330), y=-25, z=220),
                        s3d.at(s3d.ellipse(90, 200), y=-40, z=246))
    parts.append(s3d.material(body, *FLANK))

    for sx in (-1, 1):
        wing = s3d.box(f"wing_patch_{sx}", 14, 190, 74)
        parts.append(s3d.at(s3d.material(wing, *WING),
                            x=sx * 88, y=-40, z=130, ry=sx * -10))
        spec = s3d.box(f"speculum_{sx}", 14, 110, 26)
        parts.append(s3d.at(s3d.material(spec, *BLUE),
                            x=sx * 94, y=-50, z=150, ry=sx * -10))

    tail = s3d.at(s3d.material(s3d.wedge("tail_tip", 56, 70, 48), *WING),
                  y=-220, z=196, rx=-20)
    parts.append(tail)

    with s3d.facets(8):
        collar = s3d.cylinder("collar", 86, 20)  # f6 below
        neck = s3d.cylinder("neck", 60, 40)
    parts.append(s3d.at(s3d.material(collar, *WHITE), y=112, z=232))
    parts.append(s3d.at(s3d.material(neck, *GREEN), y=116, z=250))
    head = s3d.chamfer(s3d.box("duck_head", 78, 84, 84), 14)
    parts.append(s3d.at(s3d.material(head, *GREEN), y=118, z=256))

    bill = s3d.at(s3d.material(s3d.box("duck_bill", 56, 78, 14), *BILL), y=188, z=282)
    parts.append(bill)

    parts.append(s3d.at(s3d.material(s3d.box("eye", 14, 14, 14), *EYE),
                        x=-34, y=148, z=308))
    parts.append(s3d.at(s3d.material(s3d.box("eye", 14, 14, 14), *EYE),
                        x=34, y=148, z=308))

    return s3d.assembly("wild_mallard_duck_waddling", *parts)
