"""Wooden Easter carrot patch planter box with six tapered carrots."""
import sand3d as s3d

PINE = ("pine", "#8F643E")
MOSS = ("moss", "#4E7E36")
ORANGE = ("plastic", "#F27820")
LEAF = ("leaf", "#4E8A32")

W, D, H = 420, 280, 280


def build():
    parts = []
    # Slatted wooden planter crate (420 x 280 x 180)
    parts.append(s3d.at(s3d.material(s3d.box("crate_floor", 420, 280, 24), *PINE), z=0))
    for sy in (-128, 128):
        parts.append(s3d.at(s3d.material(s3d.box(f"crate_side_y_{sy}", 420, 24, 156), *PINE), y=sy, z=24))
    for sx in (-198, 198):
        parts.append(s3d.at(s3d.material(s3d.box(f"crate_side_x_{sx}", 24, 232, 156), *PINE), x=sx, z=24))

    # Moss turf bed inside crate
    parts.append(s3d.at(s3d.material(s3d.box("moss_turf", 372, 232, 110), *MOSS), z=24))

    # Six tapered orange carrots with feathery leaf tops
    with s3d.facets(8):
        for i in range(6):
            cx = -135 + (i % 3) * 135
            cy = -55 + (i // 3) * 110
            parts.append(s3d.at(s3d.material(s3d.cone(f"carrot_{i}", 44, 110, d2=14), *ORANGE), x=cx, y=cy, z=134))
            parts.append(s3d.at(s3d.material(s3d.cone(f"carrot_leaf_{i}", 36, 36, d2=10), *LEAF), x=cx, y=cy, z=244))

    return s3d.assembly("sd_chick_nest_decor_carrot_patch_crate", *parts)
