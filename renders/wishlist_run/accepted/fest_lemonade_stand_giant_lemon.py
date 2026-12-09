"""Giant yellow lemon-shaped festival drink kiosk with leaf finial."""
import sand3d as s3d

YELLOW = ("plastic", "#facc15")
LEAF = ("plastic", "#15803d")
WOOD = ("oak", "#8c5a32")
STEEL = ("brushed_steel", "#b8c0c8")


def build():
    parts = []
    with s3d.facets(8):
        # Fiberglass-style dimpled giant lemon booth (1400 x 1100 x 2350)
        parts.append(s3d.at(s3d.material(s3d.cylinder("lemon_base", 1100, 960), *YELLOW), z=0))
        parts.append(s3d.at(s3d.material(s3d.dome("lemon_dome", 1100, 420), *YELLOW), z=960))
        parts.append(s3d.at(s3d.material(s3d.cone("lemon_tip", 220, 180, d2=40), *YELLOW), z=1380))
        parts.append(s3d.at(s3d.material(s3d.box("serving_counter", 1240, 320, 44), *WOOD), y=-520, z=920))
        parts.append(s3d.at(s3d.material(s3d.box("counter_post_l", 44, 44, 920), *WOOD), x=-520, y=-620, z=0))
        parts.append(s3d.at(s3d.material(s3d.box("counter_post_r", 44, 44, 920), *WOOD), x=520, y=-620, z=0))
        parts.append(s3d.at(s3d.material(s3d.box("cup_dispenser", 220, 180, 280), *STEEL), x=360, y=-480, z=964))
        parts.append(s3d.at(s3d.material(s3d.box("leaf_finial", 260, 120, 24), *LEAF), x=60, z=1540, ry=24))

    return s3d.assembly("fest_lemonade_stand_giant_lemon", *parts)
