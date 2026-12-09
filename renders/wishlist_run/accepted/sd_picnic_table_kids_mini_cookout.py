"""Kid-sized backyard picnic table with miniature pinwheel."""
import sand3d as s3d

BLUE = ("painted_metal", "#2452B8")
CREAM = ("painted_metal", "#F4F0EA")
RED = ("painted_metal", "#D82228")
YELLOW = ("plastic", "#FFE048")

WIDTH = 960
DEPTH = 880
HEIGHT = 520


def build():
    parts = []
    # Four splayed A-frame legs seated at z=0
    for sx in (-1, 1):
        for sy in (-1, 1):
            leg = s3d.at(
                s3d.material(s3d.box(f"picnic_leg_{sx}_{sy}", 48, 48, 420), *BLUE),
                x=sx * 380,
                y=sy * 220,
                z=0,
            )
            parts.append(leg)

    # Cross support beams under tabletop
    for sx in (-1, 1):
        beam = s3d.at(
            s3d.material(s3d.box(f"support_beam_{sx}", 48, 440, 48), *BLUE),
            x=sx * 380,
            z=372,
        )
        parts.append(beam)

    # 5 cream painted tabletop planks at z=420..460
    for i in range(5):
        plank = s3d.at(
            s3d.material(s3d.box(f"table_plank_{i}", WIDTH, 84, 40), *CREAM),
            x=0,
            y=-176 + i * 88,
            z=420,
        )
        parts.append(plank)

    # 2 blue painted bench planks at z=240..280
    for sy in (-1, 1):
        bench = s3d.at(
            s3d.material(s3d.box(f"bench_plank_{sy}", WIDTH, 180, 40), *BLUE),
            x=0,
            y=sy * 350,
            z=240,
        )
        parts.append(bench)

    # Miniature red-and-yellow pinwheel on tabletop
    with s3d.facets(8):
        pin_stem = s3d.at(
            s3d.material(s3d.cylinder("pinwheel_stem", 16, 44), *RED),
            x=0,
            y=0,
            z=460,
        )
        pin_hub = s3d.at(
            s3d.material(s3d.sphere("pinwheel_hub", 24), *RED),
            x=0,
            y=0,
            z=496,
        )
        parts.extend([pin_stem, pin_hub])

    for i in range(4):
        blade = s3d.at(
            s3d.material(s3d.box(f"pinwheel_blade_{i}", 28, 10, 28), *YELLOW),
            x=0,
            y=0,
            z=496,
            ry=i * 90,
        )
        parts.append(blade)

    return s3d.assembly("sd_picnic_table_kids_mini_cookout", *parts)
