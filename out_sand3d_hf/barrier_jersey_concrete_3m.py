"""Standard 3000mm concrete highway New Jersey median barrier at z=0 (3000x610x820mm).

Extruded symmetric stepped-slope Jersey cross-section (610mm base, 75mm vertical toe,
55-deg lower slope to z=330, steep upper slope narrowing to a 150mm crown) along X for
3000mm, with two rectangular drainage/forklift scupper slots (260x640x110) cut through
the bottom edge and amber glossy_plastic reflector tabs on the crown.
Materials: concrete, glossy_plastic.
"""
import sand3d as s3d

W, D, H = 3000, 610, 820
BODY_H = 810
CONCRETE = ("concrete", "#8a8578")
AMBER = ("glossy_plastic", "#e8a01e")

# Jersey section as (u, v) = (-z, y); ry=90 maps (u, v, w) -> (w, v, -u).
SECTION = [
    (0, -305), (0, 305), (-75, 305), (-330, 110),
    (-BODY_H, 75), (-BODY_H, -75), (-330, -110), (-75, -305),
]


def build():
    body = s3d.at(s3d.extrude("jersey_body", s3d.poly(SECTION), W), ry=90, x=-W / 2)
    # Two drainage / forklift scupper slots (260 x 640 x 110) through the bottom edge.
    for tag, xp in (("l", -800), ("r", 800)):
        body = s3d.cut(body, s3d.at(s3d.box(f"scupper_{tag}", 260, 640, 120), x=xp, z=50))
    body = s3d.material(body, *CONCRETE)

    # Amber reflector tabs seated on the 150mm crown, bringing the piece to z=820.
    tabs = [
        s3d.at(s3d.box(f"reflector_tab_{tag}", 200, 120, 10), x=xp, z=810)
        for tag, xp in (("l", -1000), ("c", 0), ("r", 1000))
    ]
    for tab in tabs:
        s3d.material(tab, *AMBER)

    return s3d.assembly("barrier_jersey_concrete_3m", body, *tabs)
