"""wall_concrete_retaining_3m — 3000x780x1800 mm battered concrete roadside retaining wall.

Wide footing toe, front-battered trapezoidal wall body lofted from 620 mm to 340 mm
thickness, two recessed weep-pipe bores at z=460, vertical expansion joint grooves,
and an overhanging chamfered coping ledge to z=1800.
"""
import sand3d as s3d

W = 3000
CONCRETE = ("concrete", "#9a9a92")
CONCRETE_DK = ("concrete", "#7d7d76")
STEEL = ("steel", "#5a6068")


def build():
    toe = s3d.material(s3d.at(s3d.box("footing_toe", W, 780, 220), y=0, z=0), *CONCRETE_DK)

    # battered wall body: 620 thick at z=220 tapering to 340 at z=1680, back face plumb at y=+310
    body = s3d.loft(
        "wall_body",
        s3d.at(s3d.rect(W, 620), y=0, z=220),
        s3d.at(s3d.rect(W, 340), y=140, z=1680),
    )
    # vertical expansion joint grooves (14 mm wide, ~30 mm deep) tracking the battered face
    for gx in (-1000, 0, 1000):
        groove = s3d.loft(
            f"groove_cut_{gx}",
            s3d.at(s3d.rect(14, 120), x=gx, y=-340, z=225),
            s3d.at(s3d.rect(14, 120), x=gx, y=-60, z=1675),
        )
        body = s3d.cut(body, groove)
    # two recessed weep-pipe bores d=110 at z=460+ through the wall
    with s3d.facets(8):
        for wx in (-750, 750):
            bore = s3d.at(s3d.cylinder(f"weep_cut_{wx}", 110, 900), x=wx, y=400, z=515, rx=90)
            body = s3d.cut(body, bore)
    body = s3d.material(body, *CONCRETE)

    # steel coping edge strip along the front lip
    strip = s3d.at(s3d.box("coping_steel_strip", W, 40, 24), y=-200, z=1752)
    strip = s3d.material(strip, *STEEL)

    # overhanging chamfered coping ledge z=1680..1800
    coping = s3d.box("coping_ledge", W, 560, 120)
    coping = s3d.chamfer(coping, 30)
    coping = s3d.material(s3d.at(coping, y=90, z=1680), *CONCRETE_DK)

    return s3d.assembly("wall_concrete_retaining_3m", toe, body, strip, coping)
