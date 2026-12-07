"""Wall-mounted 6-cue tavern walnut billiard rack with chalk cubes."""
import sand3d as s3d

WALNUT = ("walnut", "#563520")
BIRCH = ("birch", "#DEC08C")
CUE_DARK = ("walnut", "#4A2B18")
CHALK = ("foam", "#2D7CC8")

WIDTH = 720
DEPTH = 110
HEIGHT = 1480


def build():
    parts = []
    # Walnut backboard (z=0..1480) at y=+39 (spanning y=+23..+55)
    backboard = s3d.at(
        s3d.material(s3d.box("cue_rack_backboard", WIDTH, 32, HEIGHT), *WALNUT),
        y=39,
        z=0,
    )
    # Bottom butt-cup base ledge (z=0..46, stops cleanly at y=+23 against backboard)
    base_ledge = s3d.at(
        s3d.material(s3d.box("cue_rack_base_ledge", WIDTH, 78, 46), *WALNUT),
        y=-16,
        z=0,
    )
    # Top clip rail (z=1160..1210, stops cleanly at y=+23 against backboard)
    top_rail = s3d.at(
        s3d.material(s3d.box("cue_rack_top_rail", WIDTH, 58, 50), *WALNUT),
        y=-6,
        z=1160,
    )
    parts.extend([backboard, base_ledge, top_rail])

    # 6 tapered birch-and-walnut pool cue cones (d=32..14, h=1420, facets(8))
    with s3d.facets(8):
        for i in range(6):
            cx = -250 + i * 100
            butt = s3d.at(
                s3d.material(s3d.cylinder(f"pool_cue_butt_{i + 1}", 32, 460), *CUE_DARK),
                x=cx,
                y=-14,
                z=46,
            )
            shaft = s3d.at(
                s3d.material(s3d.cone(f"pool_cue_shaft_{i + 1}", 28, 960, d2=14), *BIRCH),
                x=cx,
                y=-14,
                z=506,
            )
            parts.extend([butt, shaft])

    # Two blue foam chalk cubes seated on base ledge
    for side, cx in [("left", -305), ("right", 305)]:
        chalk = s3d.at(
            s3d.material(s3d.box(f"billiard_chalk_{side}", 26, 26, 26), *CHALK),
            x=cx,
            y=-26,
            z=46,
        )
        parts.append(chalk)

    return s3d.assembly("bar_pool_cue_wall_rack", *parts)
