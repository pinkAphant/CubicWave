"""Octagonal low-poly trophy vitrine with mirror column and award shelves."""
import sand3d as s3d

OAK = ("oak", "#7E502C")
GLASS = ("glass", "#D8EEF2")
MIRROR = ("chrome", "#D0D6DC")
GOLD = ("brass", "#D8A84E")
SILVER = ("chrome", "#BCC4CC")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("octagonal_plinth", 880, 120), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("octagonal_crown", 880, 100), *OAK), z=1880))
        parts.append(s3d.at(s3d.material(s3d.cylinder("octagonal_shelf_1", 820, 32), *OAK), z=620))
        parts.append(s3d.at(s3d.material(s3d.cylinder("octagonal_shelf_2", 820, 32), *OAK), z=1220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("octagonal_glass_shell", 820, 1660), *GLASS), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("octagonal_mirror_column", 180, 1660), *MIRROR), z=120))
    for i, (ax, ay) in enumerate(((-340, -340), (340, -340), (-340, 340), (340, 340))):
        parts.append(s3d.at(s3d.material(s3d.box(f"corner_post_{i}", 48, 48, 1660), *OAK), x=ax, y=ay, z=120))
    with s3d.facets(6):
        for i, (ax, ay, az) in enumerate(((-220, -180, 652), (220, -180, 652), (-220, 180, 1252), (220, 180, 1252))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"award_cup_{i}", 110, 180), *(GOLD if i % 2 == 0 else SILVER)), x=ax, y=ay, z=az))
    return s3d.assembly("ev_trophy_case_octagonal_vitrine", *parts)
