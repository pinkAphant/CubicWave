"""Hanging Heavy Sandbag Gallows 740x740x1860 mm seated at z=0: braced oak corner post suspending a leather cylindrical punch bag on steel chains."""
import sand3d as s3d

OAK = ("oak", "#6B462A")
LEATHER = ("leather", "#6A4228")
STEEL = ("steel", "#383E46")


def build():
    parts = []
    # Oak corner post + crossbeam + diagonal brace
    parts.append(s3d.at(s3d.material(s3d.box("post_base", 140, 140, 1860), *OAK), x=-290, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("crossbeam", 740, 110, 110), *OAK), x=0, z=1750))
    parts.append(s3d.at(s3d.material(s3d.box("diag_brace", 90, 90, 620), *OAK), x=-180, z=1180, ry=42))

    with s3d.facets(10):
        # Suspended leather cylindrical punch bag
        parts.append(s3d.at(s3d.material(s3d.cylinder("punch_bag", 320, 760), *LEATHER), x=120, z=420))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bag_top_cap", 336, 44), *LEATHER), x=120, z=1180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bag_bot_cap", 336, 44), *LEATHER), x=120, z=396))
        # Steel suspension chains
        parts.append(s3d.at(s3d.material(s3d.cylinder("chain_l", 24, 570), *STEEL), x=20, z=1220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("chain_r", 24, 570), *STEEL), x=220, z=1220))

    return s3d.assembly("training_heavy_sandbag_post", *parts)
