"""Wall-mounted surf-turquoise offset electric guitar on a walnut plaque."""
import sand3d as s3d

WALNUT = ("walnut", "#664125")
RUBBER = ("rubber", "#23262A")
TURQUOISE = ("glossy_plastic", "#3EA8A6")
CREAM = ("plastic", "#F2EAD3")
CHROME = ("chrome", "#DFE4EA")
BIRCH = ("birch", "#DEC08E")
DARK_WOOD = ("walnut", "#4A2E1A")

BODY_T = 42


def build():
    parts = []

    plaque = s3d.at(
        s3d.material(s3d.box("wall_plaque", 110, 24, 170), *WALNUT),
        x=0,
        y=64,
        z=760,
    )
    yoke_stem = s3d.at(
        s3d.material(s3d.box("yoke_stem", 22, 54, 22), *RUBBER),
        x=0,
        y=26,
        z=830,
    )
    parts.extend([plaque, yoke_stem])

    with s3d.facets(6):
        for sx in (-1, 1):
            arm = s3d.at(
                s3d.material(s3d.cylinder(f"yoke_arm_{sx}", 16, 48), *RUBBER),
                x=sx * 24,
                y=16,
                z=830,
                rx=90,
            )
            parts.append(arm)

    # Lean offset solid body (no fillet to stay well under tri_budget)
    body_pts = [
        (-40, 0),
        (95, 16),
        (168, 86),
        (164, 164),
        (106, 232),
        (92, 290),
        (122, 344),
        (96, 388),
        (46, 330),
        (-36, 330),
        (-64, 370),
        (-112, 412),
        (-136, 376),
        (-104, 240),
        (-152, 162),
        (-172, 86),
        (-134, 18),
    ]
    body = s3d.at(
        s3d.material(s3d.extrude("offset_body", s3d.poly(body_pts), BODY_T), *TURQUOISE),
        x=0,
        y=10,
        z=0,
        rx=90,
    )
    parts.append(body)

    pg_pts = [
        (0, 74),
        (104, 100),
        (112, 182),
        (74, 240),
        (92, 308),
        (60, 334),
        (-36, 314),
        (-56, 240),
        (-38, 160),
    ]
    pickguard = s3d.at(
        s3d.material(s3d.extrude("cream_pickguard", s3d.poly(pg_pts), 10), *CREAM),
        x=12,
        y=-32,
        z=74,
        rx=90,
    )
    parts.append(pickguard)

    vibrato = s3d.at(
        s3d.material(s3d.box("chrome_vibrato", 84, 16, 68), *CHROME),
        x=-8,
        y=-40,
        z=76,
    )
    parts.append(vibrato)

    for i, pz in enumerate((195, 265)):
        pu = s3d.at(
            s3d.material(s3d.box(f"pickup_{i}", 76, 12, 22), *CREAM),
            x=0,
            y=-48,
            z=pz,
        )
        parts.append(pu)

    neck = s3d.at(
        s3d.material(s3d.box("birch_neck", 44, 20, 488), *BIRCH),
        x=0,
        y=-10,
        z=328,
    )
    fretboard = s3d.at(
        s3d.material(s3d.box("fretboard", 46, 10, 488), *DARK_WOOD),
        x=0,
        y=-24,
        z=326,
    )
    headstock = s3d.at(
        s3d.material(s3d.box("headstock", 74, 18, 225), *BIRCH),
        x=12,
        y=-10,
        z=815,
    )
    parts.extend([neck, fretboard, headstock])

    with s3d.facets(6):
        for i in range(6):
            tuner = s3d.at(
                s3d.material(s3d.cylinder(f"chrome_tuner_{i}", 12, 26), *CHROME),
                x=-48,
                y=-10,
                z=842 + i * 32,
                ry=90,
            )
            parts.append(tuner)

    return s3d.assembly("inst_guitar_electric_wall", *parts)
