"""Standing summer cookout surfboard welcome sign with flower lei."""
import sand3d as s3d

SAND = ("sand", "#E2CFA2")
BLUE = ("glossy_plastic", "#2488C8")
YELLOW = ("glossy_plastic", "#F4E248")
LEI = ("leaf", "#FF5E9C")

WIDTH = 680
DEPTH = 420
HEIGHT = 1880


def build():
    parts = []
    # Weighted sand base block (680 x 420 x 120)
    base = s3d.at(s3d.material(s3d.box("podium_base", WIDTH, DEPTH, 120), *SAND), z=0)
    parts.append(base)

    # Striped surfboard standing upright on base (z=120..1880)
    with s3d.facets(10):
        board_outer = s3d.at(
            s3d.material(s3d.cylinder("surfboard_body", 420, 1760), *BLUE),
            x=0,
            y=0,
            z=120,
        )
        board_stripe = s3d.at(
            s3d.material(s3d.cylinder("surfboard_stripe", 436, 260), *YELLOW),
            x=0,
            y=0,
            z=1180,
        )
        parts.extend([board_outer, board_stripe])

    # Flower lei draped across surfboard (width 680 mm)
    with s3d.facets(6):
        for i, lx in enumerate((-280, -140, 0, 140, 280)):
            lz = 1020 - (i % 2) * 40
            bead = s3d.at(
                s3d.material(s3d.sphere(f"lei_bead_{i}", 60), *LEI),
                x=lx,
                y=-210,
                z=lz,
            )
            parts.append(bead)

    return s3d.assembly("sd_parade_podium_tiki_surfboard_welcome", *parts)
