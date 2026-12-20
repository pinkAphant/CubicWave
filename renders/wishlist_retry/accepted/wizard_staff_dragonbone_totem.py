"""Dragonbone Totem Staff 220x180x1840 mm: steel core shaft, leather grip, bone ribs, ember stone."""
import sand3d as s3d

SHAFT = ("steel", "#32363E")
GRIP = ("leather", "#5A3420")
BONE = ("ceramic", "#E4D9BE")
EMBER = ("light", "#FF5828")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("staff_foot", 44, 140), *SHAFT), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("staff_shaft", 34, 1500), *SHAFT), z=140))
        parts.append(s3d.at(s3d.material(s3d.cylinder("grip_wrap", 46, 260), *GRIP), z=760))
        parts.append(s3d.at(s3d.material(s3d.cone("crown_collar", 60, 90, d2=110), *BONE), z=1640))
        parts.append(s3d.at(s3d.material(s3d.sphere("ember_stone", 110), *EMBER), z=1730))
    # curved bone ribs cradling the ember stone
    for i, (sx, sy) in enumerate(((-1, 0), (1, 0), (0, -1), (0, 1))):
        parts.append(s3d.at(s3d.material(s3d.box(f"bone_rib_{i}", 22, 22, 150), *BONE),
                            x=sx * 79, y=sy * 79, z=1690, rx=sy * 12, ry=-sx * 12))
    return s3d.assembly("wizard_staff_dragonbone_totem", *parts)
