"""C12 9000x3000x4650 mm full competition vert half-pipe bay."""
import math
import sand3d as s3d

SKATELITE = ("plastic", "#8E9296")
BIRCH = ("birch", "#D4BA91")
PINE = ("pine", "#B08450")
CHROME = ("chrome", "#CCD4DC")
RAIL_DARK = ("painted_metal", "#323840")


def _ramp_side_poly(sign_x):
    # Profile in (x, z) for one half of the vert ramp
    pts = [(sign_x * 1300, 200)]
    cx = sign_x * 1300
    cz = 3000
    r = 2800
    for i in range(1, 13):
        ang = (math.pi / 2.0) * (i / 12.0)
        px = round(cx + sign_x * r * math.sin(ang))
        pz = round(cz - r * math.cos(ang))
        pts.append((px, pz))
    pts.append((sign_x * 4100, 3600))
    pts.append((sign_x * 4500, 3600))
    pts.append((sign_x * 4500, 0))
    pts.append((sign_x * 1300, 0))
    return s3d.poly(pts)


def build():
    parts = []

    flat_bottom = s3d.at(
        s3d.material(s3d.box("halfpipe_flat_bottom", 2600, 3000, 200), *SKATELITE),
        x=0,
        y=0,
        z=0,
    )
    parts.append(flat_bottom)

    # Opposing curved transitions + vertical walls + top decks
    for side, sx in (("left", -1), ("right", 1)):
        ramp = s3d.at(
            s3d.material(
                s3d.extrude(f"vert_transition_{side}", _ramp_side_poly(sx), 3000),
                *BIRCH,
            ),
            x=0,
            y=1500,
            z=0,
            rx=90,
        )
        parts.append(ramp)

        with s3d.facets(10):
            coping = s3d.at(
                s3d.material(s3d.cylinder(f"chrome_coping_{side}", 65, 2992), *CHROME),
                x=sx * 4100,
                y=1496,
                z=3600,
                rx=90,
            )
            parts.append(coping)

        # Rear tubular guardrails (z=3600..4650)
        for p_idx, py in enumerate((-1400, 0, 1400)):
            post = s3d.at(
                s3d.material(s3d.box(f"rail_post_{side}_{p_idx}", 42, 42, 1042), *RAIL_DARK),
                x=sx * 4450,
                y=py,
                z=3600,
            )
            parts.append(post)
        top_rail = s3d.at(
            s3d.material(s3d.box(f"top_guardrail_{side}", 50, 2900, 50), *RAIL_DARK),
            x=sx * 4450,
            y=0,
            z=4600,
        )
        mid_rail = s3d.at(
            s3d.material(s3d.box(f"mid_guardrail_{side}", 40, 2900, 40), *RAIL_DARK),
            x=sx * 4450,
            y=0,
            z=4100,
        )
        parts.extend([top_rail, mid_rail])

    return s3d.assembly("c12_skate_halfpipe_vert_9x3", *parts)
