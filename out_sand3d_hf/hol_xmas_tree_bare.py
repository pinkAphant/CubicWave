"""Unadorned 1.85 m indoor holiday pine tree with steel cross-foot stand and 5 evergreen tiers."""
import sand3d as s3d

STAND_SPAN = 640
STAND_H = 36
TRUNK_D = 96

STEEL = ("painted_metal", "#2A2E34")
BARK = ("bark", "#5E3F27")
PINE_LEAF = ("leaf", "#2A633E")


def build():
    parts = []
    # Cross-foot stand at z=0 (non-overlapping arms)
    parts.append(s3d.at(s3d.material(s3d.box("stand_bar_x", STAND_SPAN, 52, STAND_H), *STEEL), z=0))
    arm_len = (STAND_SPAN - 52) // 2
    arm_cy = (52 + arm_len) // 2
    parts.append(s3d.at(s3d.material(s3d.box("stand_bar_py", 52, arm_len, STAND_H), *STEEL), y=arm_cy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stand_bar_ny", 52, arm_len, STAND_H), *STEEL), y=-arm_cy, z=0))

    with s3d.facets(12):
        collar = s3d.material(s3d.cylinder("stand_collar", 120, 84), *STEEL)
        parts.append(s3d.at(collar, z=STAND_H))

        trunk = s3d.material(s3d.cylinder("tree_trunk", TRUNK_D, 240), *BARK)
        parts.append(s3d.at(trunk, z=STAND_H + 84))

        # 5 stacked overlapping 10-gon evergreen needle-tier cones (z = 300..1850)
        tiers = [
            (1040, 260, 460, 300),
            (860, 210, 420, 620),
            (680, 160, 380, 920),
            (500, 110, 340, 1200),
            (320, 0, 410, 1440),
        ]
        for idx, (d_bot, d_top, h, z0) in enumerate(tiers, 1):
            cone = s3d.material(s3d.cone(f"pine_tier_{idx}", d_bot, h, d2=d_top), *PINE_LEAF)
            parts.append(s3d.at(cone, z=z0))

    return s3d.assembly("hol_xmas_tree_bare", *parts)
