"""Modern triangular copper-pipe wedding arch with hanging Edison bulbs."""
import sand3d as s3d

COPPER = ("copper", "#C46D3B")
CONCRETE = ("concrete", "#8D8E90")
BULB = ("light", "#FFE2A8")

WIDTH = 2200
DEPTH = 540
HEIGHT = 2400


def build():
    parts = []
    # Concrete plinth blocks at z=0..120
    for side, sx in [("left", -1), ("right", 1)]:
        plinth = s3d.at(
            s3d.material(s3d.box(f"plinth_{side}", 220, DEPTH, 120), *CONCRETE),
            x=sx * (WIDTH // 2 - 110),
            z=0,
        )
        parts.append(plinth)

    # A-frame copper tubular rafters (2200 mm wide at base, 2400 mm tall)
    with s3d.facets(8):
        for side, sx in [("left", -1), ("right", 1)]:
            rafter = s3d.at(
                s3d.material(s3d.cylinder(f"copper_rafter_{side}", 48, 2420), *COPPER),
                x=sx * (WIDTH // 2 - 24),
                z=110,
                ry=sx * 21,
            )
            parts.append(rafter)

        # Horizontal copper crossbar at z=1100
        crossbar = s3d.at(
            s3d.material(s3d.cylinder("copper_crossbar", 36, 1100), *COPPER),
            x=-550,
            y=-120,
            z=1100,
            ry=90,
        )
        parts.append(crossbar)

        # Hanging Edison bulb string across crossbar
        for i, bx in enumerate([-360, -120, 120, 360]):
            drop = 180 + (i % 2) * 60
            cord = s3d.at(
                s3d.material(s3d.cylinder(f"bulb_cord_{i}", 12, drop), *COPPER),
                x=bx,
                y=-120,
                z=1100 - drop,
            )
            bulb = s3d.at(
                s3d.material(s3d.sphere(f"edison_bulb_{i}", 64), *BULB),
                x=bx,
                y=-120,
                z=1100 - drop - 56,
            )
            parts.extend([cord, bulb])

    return s3d.assembly("sd_wedding_arch_triangle_modern_copper", *parts)
