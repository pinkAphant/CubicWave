"""Alert hunched black crow perched solidly at z=0 (160x380x290 mm).

Two splayed dark three-toe feet, stout angled tarsus legs, a hunched glossy-black
8-facet torso pitched upward, angular folded wing wedges, a straight flat tail plank,
a slightly cocked blocky head with bead eyes, and a heavy chisel beak.
"""
import sand3d as s3d

BLACK = ("velvet", "#15161A")
WING = ("leather", "#23242B")
DARK = ("rubber", "#1A1B1E")
EYE = ("glossy_plastic", "#0A0A0C")


def build():
    parts = []

    for sx in (-1, 1):
        toes = []
        for i, ta in enumerate((-32, 0, 32)):
            toe = s3d.at(s3d.box(f"toe_{i}", 14, 44, 12),
                         x=sx * 38 + ta * 0.6, y=16, z=0, rz=ta)
            toes.append(toe)
        foot = s3d.group(f"foot_{sx}", *toes)
        parts.append(s3d.material(foot, *DARK))
        with s3d.facets(6):
            leg = s3d.cylinder(f"tarsus_{sx}", 16, 74)
        parts.append(s3d.at(s3d.material(leg, *DARK), x=sx * 38, y=2, z=8, rx=-12))

    with s3d.facets(8):
        torso = s3d.loft("torso",
                         s3d.at(s3d.ellipse(88, 150), y=-24, z=70),
                         s3d.at(s3d.ellipse(128, 200), y=0, z=140),
                         s3d.at(s3d.ellipse(78, 128), y=28, z=205))
    parts.append(s3d.material(torso, *BLACK))

    for sx in (-1, 1):
        wing = s3d.wedge(f"wing_{sx}", 16, 176, 92, top=6)
        parts.append(s3d.at(s3d.material(wing, *WING),
                            x=sx * 66, y=-14, z=110, ry=sx * -8, rz=sx * 4))

    tail = s3d.at(s3d.material(s3d.box("tail_plank", 58, 160, 14), *BLACK),
                  y=-150, z=142, rx=8)
    parts.append(tail)

    head = s3d.chamfer(s3d.box("head", 82, 88, 88), 12)
    head = s3d.at(s3d.material(head, *BLACK), y=64, z=202, rz=8)
    parts.append(head)

    beak = s3d.at(s3d.material(s3d.chamfer(s3d.box("beak", 24, 62, 18), 6), *WING),
                  y=118, z=238)
    parts.append(beak)

    parts.append(s3d.at(s3d.material(s3d.box("eye", 14, 14, 14), *EYE),
                        x=-38, y=84, z=252))
    parts.append(s3d.at(s3d.material(s3d.box("eye", 14, 14, 14), *EYE),
                        x=38, y=84, z=252))

    return s3d.assembly("wild_crow_perched", *parts)
