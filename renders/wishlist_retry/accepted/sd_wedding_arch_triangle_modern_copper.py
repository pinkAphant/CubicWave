"""Modern triangular copper-pipe wedding arch with hanging Edison bulbs."""
import sand3d as s3d

COPPER = ("copper", "#C46D3B")
CONCRETE = ("concrete", "#8D8E90")
LIGHT = ("light", "#FFE2A8")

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
            y=0,
            z=0,
        )
        parts.append(plinth)

    # A-frame copper tubular rafters (2200 mm wide at base, 2400 mm tall)
    with s3d.facets(8):
        rafter_l = s3d.wire(
            "rafter_left",
            [(-1000, 0, 120), (0, 0, HEIGHT - 32)],
            64,
        )
        rafter_r = s3d.wire(
            "rafter_right",
            [(1000, 0, 120), (0, 0, HEIGHT - 32)],
            64,
        )
        crossbar = s3d.wire(
            "crossbar_tie",
            [(-620, 0, 920), (620, 0, 920)],
            48,
        )
        parts.extend([
            s3d.material(rafter_l, *COPPER),
            s3d.material(rafter_r, *COPPER),
            s3d.material(crossbar, *COPPER),
        ])

    # Hanging Edison bulb string across crossbar
    for i, bx in enumerate([-420, -140, 140, 420]):
        drop = 260 if i % 2 == 0 else 380
        with s3d.facets(6):
            cord = s3d.at(
                s3d.material(s3d.cylinder(f"bulb_cord_{i}", 12, drop), *COPPER),
                x=bx,
                y=0,
                z=920 - drop,
            )
            bulb = s3d.at(
                s3d.material(s3d.sphere(f"edison_bulb_{i}", 56), *LIGHT),
                x=bx,
                y=0,
                z=920 - drop - 56,
            )
            parts.extend([cord, bulb])

    return s3d.assembly("sd_wedding_arch_triangle_modern_copper", *parts)
