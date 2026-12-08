"""Five-slot folding tubular steel multi-guitar rack."""
import sand3d as s3d

STEEL = ("steel", "#23262C")
FOAM = ("foam", "#3A3E46")

WIDTH = 780
DEPTH = 420
HEIGHT = 740


def build():
    parts = []
    # 4 tubular steel feet at z=0..16
    with s3d.facets(8):
        for sx in (-1, 1):
            for sy in (-1, 1):
                parts.append(
                    s3d.at(
                        s3d.material(s3d.cylinder(f"rack_foot_{sx}_{sy}", 28, 16), *STEEL),
                        x=sx * (WIDTH // 2 - 14),
                        y=sy * (DEPTH // 2 - 14),
                        z=0,
                    )
                )

    # Lower cradle rails (z=16..48)
    parts.append(s3d.at(s3d.material(s3d.box("cradle_rail_front", WIDTH, 32, 32), *STEEL), y=-160, z=16))
    parts.append(s3d.at(s3d.material(s3d.box("cradle_rail_back", WIDTH, 32, 32), *STEEL), y=160, z=16))
    parts.append(s3d.at(s3d.material(s3d.box("cradle_rail_left", 32, DEPTH - 64, 32), *STEEL), x=-374, z=16))
    parts.append(s3d.at(s3d.material(s3d.box("cradle_rail_right", 32, DEPTH - 64, 32), *STEEL), x=374, z=16))

    # 4 vertical tubular steel posts (z=48..740)
    with s3d.facets(8):
        for sx in (-1, 1):
            for sy in (-1, 1):
                parts.append(
                    s3d.at(
                        s3d.material(s3d.cylinder(f"rack_post_{sx}_{sy}", 24, HEIGHT - 48), *STEEL),
                        x=sx * 374,
                        y=sy * 194,
                        z=48,
                    )
                )

    # Top crossbars (z=708..740)
    parts.append(s3d.at(s3d.material(s3d.box("top_bar_front", WIDTH, 32, 32), *STEEL), y=-194, z=708))
    parts.append(s3d.at(s3d.material(s3d.box("top_bar_back", WIDTH, 32, 32), *STEEL), y=194, z=708))
    parts.append(s3d.at(s3d.material(s3d.box("top_bar_left", 32, DEPTH - 64, 32), *STEEL), x=-374, z=708))
    parts.append(s3d.at(s3d.material(s3d.box("top_bar_right", 32, DEPTH - 64, 32), *STEEL), x=374, z=708))

    # 5 padded foam neck dividers (z=680..708)
    for i in range(5):
        dx = -280 + i * 140
        parts.append(s3d.at(s3d.material(s3d.box(f"foam_divider_{i}", 48, 320, 28), *FOAM), x=dx, z=680))

    return s3d.assembly("hobby_guitar_rack_5slot", *parts)
