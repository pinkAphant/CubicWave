"""Deep purple and glowing magenta/cyan cantilevered retro carport canopy."""
import sand3d as s3d

PURPLE = ("painted_metal", "#3C1E5C")
MAGENTA = ("light", "#FF2E93")
CYAN = ("light", "#00F0FF")
STEEL = ("steel", "#2A2E35")

WIDTH = 1800
DEPTH = 2200
HEIGHT = 2400


def build():
    parts = []
    # Two angled steel posts at rear (y = +950)
    for side, px in [("left", -780), ("right", 780)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"steel_post_{side}", 90, 90, HEIGHT), *STEEL), x=px, y=950, z=0))

    # Deep purple cantilevered roof canopy (z = 2160..2400)
    roof = s3d.at(s3d.material(s3d.box("canopy_roof", WIDTH, DEPTH, 240), *PURPLE), x=0, y=0, z=2160)
    parts.append(roof)

    # Glowing magenta front fascia strip & cyan side neon strips
    parts.append(s3d.at(s3d.material(s3d.box("magenta_fascia", WIDTH - 40, 24, 120), *MAGENTA), x=0, y=-1090, z=2220))
    for side, sx in [("left", -890), ("right", 890)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"cyan_strip_{side}", 20, DEPTH - 40, 60), *CYAN), x=sx, y=0, z=2250))

    return s3d.assembly("vice_neon_carport_canopy", *parts)
