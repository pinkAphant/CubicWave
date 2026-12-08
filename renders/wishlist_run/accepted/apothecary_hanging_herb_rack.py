"""Hanging Dried Herb Drying Rack 860x260x580 mm seated at z=0: oak suspended ladder frame with nine inverted herb and lavender bundles."""
import sand3d as s3d

OAK = ("oak", "#704A2C")
LEAF = ("leaf", "#48783A")
LEAF_DRY = ("leaf", "#78683A")
LAVENDER = ("leaf", "#6A5288")


def build():
    parts = []
    # Suspended ladder frame: two side posts + top crossbar + two lower rungs
    for sx in (-410, 410):
        parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}", 40, 40, 580), *OAK), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("top_bar", 860, 40, 40), *OAK), z=540))
    parts.append(s3d.at(s3d.material(s3d.box("rung_low", 820, 30, 30), *OAK), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("rung_mid", 820, 30, 30), *OAK), z=300))

    # Nine inverted hanging herb and lavender bundles
    mats = [LEAF, LEAF_DRY, LAVENDER]
    for i in range(9):
        bx = -320 + i * 80
        with s3d.facets(8):
            parts.append(s3d.at(s3d.material(s3d.cone(f"bundle_{i}", 56, 150, d2=14), *mats[i % 3]), x=bx, z=390))
    return s3d.assembly("apothecary_hanging_herb_rack", *parts)
