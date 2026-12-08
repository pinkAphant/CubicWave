"""L-shaped steel pitcher's protective frame on wheeled base wrapped in taut dark netting."""
import sand3d as s3d

STEEL = ("steel", "#C4CCD4")
NET = ("fabric", "#22262A")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    # Wheeled base skids at z=0..40
    for sx in (-980, 980):
        parts.append(s3d.at(s3d.material(s3d.box(f"skid_{sx}", 60, 1020, 40), *STEEL), x=sx, z=0))
    for sx in (-980, 980):
        for sy in (-440, 440):
            parts.append(s3d.at(s3d.material(s3d.box(f"caster_{sx}_{sy}", 56, 56, 60), *RUBBER), x=sx, y=sy, z=40))

    # L-shaped protective steel frame (z=100..2150)
    parts.append(s3d.at(s3d.material(s3d.box("post_l", 56, 56, 2050), *STEEL), x=-980, y=-460, z=100))
    parts.append(s3d.at(s3d.material(s3d.box("post_r", 56, 56, 2050), *STEEL), x=-980, y=460, z=100))
    parts.append(s3d.at(s3d.material(s3d.box("post_corner", 56, 56, 2050), *STEEL), x=980, y=460, z=100))
    parts.append(s3d.at(s3d.material(s3d.box("rail_top_l", 56, 980, 56), *STEEL), x=-980, z=2094))
    parts.append(s3d.at(s3d.material(s3d.box("rail_top_r", 2020, 56, 56), *STEEL), x=0, y=460, z=2094))
    parts.append(s3d.at(s3d.material(s3d.box("rail_mid_l", 40, 980, 40), *STEEL), x=-980, z=1100))
    parts.append(s3d.at(s3d.material(s3d.box("rail_mid_r", 2020, 40, 40), *STEEL), x=0, y=460, z=1100))

    # Taut dark netting panels
    parts.append(s3d.at(s3d.material(s3d.box("net_side", 20, 920, 1940), *NET), x=-980, z=150))
    parts.append(s3d.at(s3d.material(s3d.box("net_back", 1960, 20, 1940), *NET), x=0, y=460, z=150))
    return s3d.assembly("ev_court_goals_batting_cage_lscreen", *parts)
