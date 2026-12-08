"""Portable wheeled basketball hoop system with ballast base, glass backboard, rim, and net."""
import sand3d as s3d

PLASTIC = ("plastic", "#1E2024")
STEEL = ("steel", "#2C3036")
GLASS = ("glass", "#E6F4FA")
ORANGE = ("painted_metal", "#EE5A24")
WHITE = ("fabric", "#F4F4F0")
RED = ("painted_metal", "#D42626")


def build():
    parts = []
    # Wheeled ballast base seated at z=0
    with s3d.facets(8):
        for wx in (-420, 420):
            for wy in (-520, 520):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"wheel_{wx}_{wy}", 90, 48), *PLASTIC), x=wx, y=wy, z=45, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("ballast_base", 1020, 1320, 220), *PLASTIC), z=60))

    # Angled steel pole
    parts.append(s3d.at(s3d.material(s3d.box("hoop_pole", 110, 110, 2720), *STEEL), y=520, z=230))
    parts.append(s3d.at(s3d.material(s3d.box("backboard_arm", 90, 420, 90), *STEEL), y=310, z=2680))

    # Glass backboard with red shooter's square
    parts.append(s3d.at(s3d.material(s3d.box("glass_backboard", 1080, 24, 720), *GLASS), y=110, z=2230))
    parts.append(s3d.at(s3d.material(s3d.box("shooter_square_top", 460, 16, 24), *RED), y=94, z=2480))
    parts.append(s3d.at(s3d.material(s3d.box("shooter_square_bot", 460, 16, 24), *RED), y=94, z=2280))
    parts.append(s3d.at(s3d.material(s3d.box("shooter_square_l", 24, 16, 200), *RED), x=-218, y=94, z=2280))
    parts.append(s3d.at(s3d.material(s3d.box("shooter_square_r", 24, 16, 200), *RED), x=218, y=94, z=2280))

    # Orange rim and white fabric net
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.torus("basketball_rim", 450, 22), *ORANGE), y=-130, z=2320))
        parts.append(s3d.at(s3d.material(s3d.cone("basketball_net", 420, 380, d2=180), *WHITE), y=-130, z=1940))

    return s3d.assembly("hobby_basketball_hoop_portable", *parts)
