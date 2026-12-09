"""Three-tier spring floral planter ladder with six pots of tulips, pansies, and ivy."""
import sand3d as s3d

MINT = ("pine", "#A8D8B8")
POT = ("ceramic", "#EAE4D8")
SOIL = ("soil", "#3E2B1E")
LEAF = ("leaf", "#528838")
TULIP_RED = ("glossy_plastic", "#D63447")
PANSY_PURPLE = ("glossy_plastic", "#7B4B9E")
PANSY_YELLOW = ("glossy_plastic", "#F2C94C")

WIDTH = 680
DEPTH = 520
HEIGHT = 1280


def build():
    parts = []
    # Mint-painted wooden A-frame ladder (680 x 520 x 1280)
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"ladder_post_f_{sx}", 44, 44, 1280), *MINT), x=sx * 318, y=-238, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"ladder_post_b_{sx}", 44, 44, 1280), *MINT), x=sx * 318, y=238, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"ladder_side_rail_{sx}", 36, 520, 36), *MINT), x=sx * 318, y=0, z=1244))

    # Three stepped shelves holding 6 ceramic pots (2 per shelf)
    for tier, (sz, sy) in enumerate(((280, -140), (620, 0), (960, 140))):
        parts.append(s3d.at(s3d.material(s3d.box(f"ladder_shelf_{tier}", 636, 220, 28), *MINT), y=sy, z=sz))
        for sx in (-1, 1):
            px = sx * 160
            pot = s3d.at(s3d.material(s3d.box(f"flower_pot_{tier}_{sx}", 140, 140, 130), *POT), x=px, y=sy, z=sz + 28)
            soil = s3d.at(s3d.material(s3d.box(f"pot_soil_{tier}_{sx}", 120, 120, 20), *SOIL), x=px, y=sy, z=sz + 158)
            parts.extend([pot, soil])

            if sx == -1:
                # Red tulips
                for dx, dy in ((-30, -20), (30, 20), (0, -30)):
                    parts.append(s3d.at(s3d.material(s3d.box(f"tulip_stem_{tier}_{dx}_{dy}", 14, 14, 140), *LEAF), x=px + dx, y=sy + dy, z=sz + 178))
                    parts.append(s3d.at(s3d.material(s3d.box(f"tulip_bud_{tier}_{dx}_{dy}", 44, 44, 56), *TULIP_RED), x=px + dx, y=sy + dy, z=sz + 318))
            else:
                # Pansies + trailing ivy
                for dx, dy in ((-32, -24), (32, 24), (0, 32)):
                    parts.append(s3d.at(s3d.material(s3d.box(f"pansy_leaf_{tier}_{dx}_{dy}", 48, 48, 36), *LEAF), x=px + dx, y=sy + dy, z=sz + 178))
                parts.append(s3d.at(s3d.material(s3d.box(f"pansy_bloom_a_{tier}", 56, 56, 44), *PANSY_PURPLE), x=px - 24, y=sy - 20, z=sz + 214))
                parts.append(s3d.at(s3d.material(s3d.box(f"pansy_bloom_b_{tier}", 56, 56, 44), *PANSY_YELLOW), x=px + 24, y=sy + 20, z=sz + 214))
                parts.append(s3d.at(s3d.material(s3d.box(f"trailing_ivy_{tier}", 44, 44, 180), *LEAF), x=px + sx * 60, y=sy - 60, z=sz - 120))

    return s3d.assembly("sd_tulip_planter_tiered_herb_ladder_spring", *parts)
