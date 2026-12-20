"""Deep purple and glowing neon cantilevered retro carport canopy."""
import sand3d as s3d

PURPLE = ("painted_metal", "#3C1E5C")
MAGENTA = ("light", "#FF2E93")
CYAN = ("light", "#00F0FF")
STEEL = ("brushed_steel", "#B8C2CC")

WIDTH = 1800
DEPTH = 2200
HEIGHT = 2400


def build():
    parts = []
    # Two angled steel posts at rear (y=+950)
    for side, sx in [("left", -1), ("right", 1)]:
        post = s3d.at(
            s3d.material(s3d.box(f"steel_post_{side}", 90, 90, 2240), *STEEL),
            x=sx * 780,
            y=950,
            z=0,
        )
        parts.append(post)

    # Deep purple cantilevered roof canopy (z=2240..2400)
    roof = s3d.at(
        s3d.material(s3d.box("carport_roof", WIDTH, DEPTH, 160), *PURPLE),
        x=0,
        y=0,
        z=2240,
    )
    parts.append(roof)

    # Glowing magenta front fascia strip
    fascia = s3d.at(
        s3d.material(s3d.box("magenta_fascia", WIDTH - 40, 24, 100), *MAGENTA),
        x=0,
        y=-1090,
        z=2270,
    )
    parts.append(fascia)

    # Glowing cyan side neon strips
    for side, sx in [("left", -1), ("right", 1)]:
        strip = s3d.at(
            s3d.material(s3d.box(f"cyan_strip_{side}", 24, DEPTH - 40, 60), *CYAN),
            x=sx * 890,
            y=0,
            z=2290,
        )
        parts.append(strip)

    return s3d.assembly("vice_neon_carport_canopy", *parts)
