"""Stylized low-poly 4-tier circus bleacher plank section with handrails."""
import sand3d as s3d

STEEL = ("steel", "#454B52")
PINE = ("pine", "#C4965A")

W, D, H = 2400, 1600, 1350


def build():
    parts = []
    # 4-tier steel angle-iron frame (z=0..1350)
    for sx in (-1160, 1160):
        for sy in (-760, 0, 760):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 60, 60, H), *STEEL), x=sx, y=sy, z=0))
    for tier in range(4):
        ty = -600 + tier * 400
        tz = 280 + tier * 280
        parts.append(s3d.at(s3d.material(s3d.box(f"tier_beam_{tier}", W, 360, 40), *STEEL), y=ty, z=tz))

    # Pine spectator bench planks
    for tier in range(4):
        ty = -600 + tier * 400
        tz = 320 + tier * 280
        parts.append(s3d.at(s3d.material(s3d.box(f"bench_plank_{tier}", W - 40, 320, 44), *PINE), y=ty, z=tz))

    # Side handrails
    for sx in (-1160, 1160):
        parts.append(s3d.at(s3d.material(s3d.box(f"handrail_{sx}", 44, D, 44), *PINE), x=sx, z=H - 44))

    return s3d.assembly("ev_circus_tent_rig_bleacher_plank_section", *parts)
