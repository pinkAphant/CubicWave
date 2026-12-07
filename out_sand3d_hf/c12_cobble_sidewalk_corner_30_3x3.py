"""C12 3000x3000x150 mm 30-degree mitered cobble sidewalk corner with granite curb."""
import math
import sand3d as s3d

PAVER = ("rock", "#7B7770")
GRANITE = ("rock", "#928E86")

W, D, H = 3000, 3000, 150


def build():
    parts = []
    # 140 mm tall cobble paver deck seated at z=0..140
    paver_deck = s3d.at(s3d.material(s3d.box("cobble_paver_deck", 3000, 3000, 140), *PAVER), x=0, y=0, z=0)
    parts.append(paver_deck)

    # 500 mm chamfered granite curb turning 30 degrees along front-left edge (stepped Z to avoid coplanar Z-fighting)
    curb_a = s3d.at(
        s3d.material(s3d.box("granite_curb_straight", 1690, 500, 28), *GRANITE),
        x=645, y=-1240, z=122,
    )
    curb_b = s3d.at(
        s3d.material(s3d.box("granite_curb_miter30", 1400, 500, 30), *GRANITE),
        x=-680, y=-820, z=116, rz=30,
    )
    parts.extend([curb_a, curb_b])

    return s3d.assembly("c12_cobble_sidewalk_corner_30_3x3", *parts)
