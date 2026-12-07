"""Folded cardboard matchbook with striker strip and row of red-tipped matches (54x60x16 mm)."""
import sand3d as s3d

COVER = ("fabric", "#1F4B8E")
STRIKER = ("concrete", "#4A2E20")
WOOD = ("pine", "#E0C088")
TIP = ("glossy_plastic", "#D42626")


def build():
    parts = [
        s3d.material(s3d.box("mb_back", 52, 56, 4), *COVER),
        s3d.at(s3d.material(s3d.box("mb_striker", 52, 12, 5), *STRIKER), y=-22, z=2),
        s3d.at(s3d.material(s3d.box("mb_flap", 52, 34, 4), *COVER), y=12, z=12, rx=18),
    ]
    for i in range(6):
        mx = -20 + i * 8
        parts.append(s3d.at(s3d.material(s3d.box(f"match_stem_{i}", 4, 34, 4), *WOOD), x=mx, y=-2, z=4))
        with s3d.facets(6):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"match_tip_{i}", 7), *TIP), x=mx, y=-18, z=4))
    return s3d.assembly("smoke_matchbook_open", *parts)
