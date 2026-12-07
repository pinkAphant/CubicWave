"""Soprano ukulele seated upright on a tiny oak tabletop cradle stand."""
import sand3d as s3d

OAK = ("oak", "#A97C4A")
BIRCH = ("birch", "#D8AE72")
WALNUT = ("walnut", "#5A3921")
WHITE = ("plastic", "#F2F0EA")
DARK = ("walnut", "#2B1B10")

BODY_D = 64
UKE_Z = 42


def build():
    parts = []

    for sx in (-1, 1):
        side = s3d.at(
            s3d.material(s3d.box(f"stand_side_{sx}", 16, 158, 95), *OAK),
            x=sx * 64,
            y=0,
            z=0,
        )
        arm = s3d.at(
            s3d.material(s3d.box(f"stand_arm_{sx}", 12, 65, 22), *OAK),
            x=sx * 54,
            y=-48,
            z=40,
        )
        parts.extend([side, arm])

    cross = s3d.at(
        s3d.material(s3d.box("stand_crossbar", 128, 22, 28), *OAK),
        x=0,
        y=38,
        z=18,
    )
    parts.append(cross)

    fig8_pts = [
        (-52, 0),
        (52, 0),
        (102, 42),
        (104, 98),
        (68, 144),
        (60, 174),
        (78, 212),
        (66, 250),
        (24, 266),
        (-24, 266),
        (-66, 250),
        (-78, 212),
        (-60, 174),
        (-68, 144),
        (-104, 98),
        (-102, 42),
    ]
    raw_body = s3d.at(
        s3d.material(s3d.extrude("ukulele_body", s3d.poly(fig8_pts), BODY_D), *BIRCH),
        x=0,
        y=24,
        z=UKE_Z,
        rx=90,
    )
    with s3d.facets(8):
        sh_cut = s3d.at(
            s3d.cylinder("sound_hole_cut", 56, 24),
            x=0,
            y=-20,
            z=UKE_Z + 172,
            rx=90,
        )
        body = s3d.cut(raw_body, sh_cut)
        sh_backing = s3d.at(
            s3d.material(s3d.cylinder("sound_hole_interior", 58, 12), *DARK),
            x=0,
            y=-16,
            z=UKE_Z + 172,
            rx=90,
        )
    parts.extend([body, sh_backing])

    bridge = s3d.at(
        s3d.material(s3d.box("walnut_bridge", 76, 12, 22), *WALNUT),
        x=0,
        y=-44,
        z=UKE_Z + 74,
    )
    neck = s3d.at(
        s3d.material(s3d.box("birch_neck", 36, 18, 174), *BIRCH),
        x=0,
        y=-28,
        z=UKE_Z + 264,
    )
    fretboard = s3d.at(
        s3d.material(s3d.box("walnut_fretboard", 38, 10, 215), *WALNUT),
        x=0,
        y=-40,
        z=UKE_Z + 220,
    )
    headstock = s3d.at(
        s3d.material(s3d.box("headstock", 54, 16, 82), *BIRCH),
        x=0,
        y=-28,
        z=UKE_Z + 436,
    )
    parts.extend([bridge, neck, fretboard, headstock])

    with s3d.facets(6):
        for sx in (-1, 1):
            for i in range(2):
                px = -46 if sx < 0 else 24
                peg = s3d.at(
                    s3d.material(s3d.cylinder(f"tuning_peg_{sx}_{i}", 12, 22), *WHITE),
                    x=px,
                    y=-28,
                    z=UKE_Z + 458 + i * 34,
                    ry=90,
                )
                parts.append(peg)

    return s3d.assembly("inst_guitar_ukulele", *parts)
