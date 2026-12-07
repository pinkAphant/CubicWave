"""fence_wrought_iron_park_3m: ornamental civic park black-steel spearhead fence on a low concrete curb (3000x260x1850mm).

Chamfered concrete coping curb (3000x260x320) at z=0, two square steel end piers (120x120, z=320..1750) topped with brass sphere finials (d=104, z=1746..1850), upper/lower horizontal steel rails, and 16 vertical square steel pickets (22x22) rising from the curb crowned with faceted pyramid spearhead tips.
"""
import sand3d as s3d

CONCRETE = ("concrete", "#9B9B93")
BLACK_STEEL = ("painted_metal", "#1B1E23")
STEEL = ("steel", "#3A3F45")
BRASS = ("brass", "#C9A24A")

CURB_H = 320
PIER_X = 1440
PICKET_N = 16
PICKET_PITCH = 172
PICKET_X0 = -1290


def build():
    curb = s3d.material(s3d.chamfer(s3d.box("fence_curb", 3000, 260, CURB_H), 20), *CONCRETE)
    s3d.at(curb, z=0)

    parts = [curb]
    for side, px in (("l", -PIER_X), ("r", PIER_X)):
        pier = s3d.material(s3d.box(f"fence_pier_{side}", 120, 120, 1430), *BLACK_STEEL)
        s3d.at(pier, x=px, z=CURB_H)
        parts.append(pier)
        with s3d.facets(8):
            finial = s3d.material(s3d.sphere(f"brass_finial_{side}", 104), *BRASS)
        s3d.at(finial, x=px, z=1746)
        parts.append(finial)

    for tag, z0 in (("lower", 480), ("upper", 1560)):
        rail = s3d.material(s3d.box(f"fence_rail_{tag}", 2800, 30, 50), *STEEL)
        s3d.at(rail, z=z0)
        parts.append(rail)

    for i in range(PICKET_N):
        px = PICKET_X0 + PICKET_PITCH * i
        picket = s3d.material(s3d.box(f"fence_picket_{i:02d}", 22, 22, 1420), *BLACK_STEEL)
        s3d.at(picket, x=px, z=CURB_H)
        parts.append(picket)
        with s3d.facets(4):
            spear = s3d.material(s3d.cone(f"spear_tip_{i:02d}", 36, 42, d2=6), *STEEL)
        s3d.at(spear, x=px, z=1740)
        parts.append(spear)

    return s3d.assembly("fence_wrought_iron_park_3m", *parts)
