"""Double-cutaway electric guitar resting upright in an A-frame floor stand."""
import sand3d as s3d

STEEL = ("steel", "#24272B")
RUBBER = ("rubber", "#1C1E22")
CHERRY = ("glossy_plastic", "#C82E29")
CREAM = ("plastic", "#F2EAD3")
BRUSHED = ("brushed_steel", "#C8CDD4")
CHROME = ("chrome", "#E2E6EC")
BIRCH = ("birch", "#DEC08E")
WALNUT = ("walnut", "#4E321D")
LEATHER = ("leather", "#342720")

BODY_T = 44
GUITAR_Z = 82


def build():
    parts = []

    with s3d.facets(6):
        for sx in (-1, 1):
            leg_f = s3d.at(
                s3d.material(s3d.cylinder(f"stand_leg_f_{sx}", 18, 355), *STEEL),
                x=sx * 198,
                y=-164,
                z=8,
                rx=-28,
            )
            leg_b = s3d.at(
                s3d.material(s3d.cylinder(f"stand_leg_b_{sx}", 18, 355), *STEEL),
                x=sx * 198,
                y=164,
                z=8,
                rx=24,
            )
            runner = s3d.at(
                s3d.material(s3d.cylinder(f"stand_runner_{sx}", 16, 336), *STEEL),
                x=sx * 198,
                y=168,
                z=12,
                rx=90,
            )
            foot_f = s3d.at(
                s3d.material(s3d.cylinder(f"stand_foot_f_{sx}", 24, 22), *RUBBER),
                x=sx * 198,
                y=-168,
                z=0,
            )
            foot_b = s3d.at(
                s3d.material(s3d.cylinder(f"stand_foot_b_{sx}", 24, 22), *RUBBER),
                x=sx * 198,
                y=168,
                z=0,
            )
            arm = s3d.at(
                s3d.material(s3d.cylinder(f"stand_cradle_arm_{sx}", 22, 265), *RUBBER),
                x=sx * 110,
                y=145,
                z=74,
                rx=90,
            )
            parts.extend([leg_f, leg_b, runner, foot_f, foot_b, arm])

        cradle_bar = s3d.at(
            s3d.material(s3d.cylinder("stand_cradle_bar", 18, 396), *STEEL),
            x=-198,
            y=135,
            z=68,
            ry=90,
        )
        crossbar = s3d.at(
            s3d.material(s3d.cylinder("stand_crossbar", 20, 396), *STEEL),
            x=-198,
            y=20,
            z=310,
            ry=90,
        )
        back_pad = s3d.at(
            s3d.material(s3d.cylinder("stand_back_pad", 34, 120), *RUBBER),
            x=-60,
            y=24,
            z=310,
            ry=90,
        )
        parts.extend([cradle_bar, crossbar, back_pad])

    body_pts = [
        (0, 0),
        (105, 8),
        (158, 62),
        (162, 136),
        (114, 198),
        (102, 245),
        (134, 304),
        (124, 362),
        (88, 378),
        (60, 326),
        (34, 318),
        (-34, 318),
        (-62, 330),
        (-92, 404),
        (-126, 392),
        (-136, 318),
        (-102, 246),
        (-114, 196),
        (-162, 136),
        (-158, 62),
        (-105, 8),
    ]
    body = s3d.at(
        s3d.material(s3d.extrude("guitar_body", s3d.poly(body_pts), BODY_T), *CHERRY),
        x=0,
        y=22,
        z=GUITAR_Z,
        rx=90,
    )
    parts.append(body)

    pg_pts = [
        (12, 72),
        (104, 88),
        (118, 162),
        (78, 224),
        (96, 294),
        (72, 324),
        (36, 304),
        (-32, 304),
        (-54, 246),
        (-34, 174),
        (-42, 102),
    ]
    pickguard = s3d.at(
        s3d.material(s3d.extrude("pickguard", s3d.poly(pg_pts), 10), *CREAM),
        x=10,
        y=-22,
        z=GUITAR_Z + 72,
        rx=90,
    )
    parts.append(pickguard)

    for i, pz in enumerate((170, 225, 280)):
        pu = s3d.at(
            s3d.material(s3d.box(f"pickup_{i}", 74, 12, 18), *BRUSHED),
            x=0,
            y=-38,
            z=GUITAR_Z + pz,
        )
        parts.append(pu)

    bridge = s3d.at(
        s3d.material(s3d.box("chrome_bridge", 82, 16, 34), *CHROME),
        x=0,
        y=-30,
        z=GUITAR_Z + 114,
    )
    parts.append(bridge)

    with s3d.facets(6):
        for i, (kx, kz) in enumerate(((72, 118), (94, 146), (104, 178))):
            knob = s3d.at(
                s3d.material(s3d.cylinder(f"volume_knob_{i}", 22, 20), *CREAM),
                x=kx,
                y=-18,
                z=GUITAR_Z + kz,
                rx=90,
            )
            parts.append(knob)

    neck = s3d.at(
        s3d.material(s3d.box("birch_neck", 46, 20, 444), *BIRCH),
        x=0,
        y=0,
        z=GUITAR_Z + 314,
    )
    fretboard = s3d.at(
        s3d.material(s3d.box("walnut_fretboard", 48, 10, 448), *WALNUT),
        x=0,
        y=-14,
        z=GUITAR_Z + 314,
    )
    headstock = s3d.at(
        s3d.material(s3d.box("headstock", 74, 18, 200), *BIRCH),
        x=12,
        y=0,
        z=GUITAR_Z + 758,
    )
    parts.extend([neck, fretboard, headstock])

    with s3d.facets(6):
        for i in range(6):
            peg = s3d.at(
                s3d.material(s3d.cylinder(f"tuning_peg_{i}", 12, 26), *CHROME),
                x=-48,
                y=0,
                z=GUITAR_Z + 782 + i * 28,
                ry=90,
            )
            parts.append(peg)

    strap_left = s3d.at(
        s3d.material(s3d.box("leather_strap_left", 36, 16, 260), *LEATHER),
        x=-112,
        y=-28,
        z=GUITAR_Z + 290,
        ry=-16,
    )
    strap_top = s3d.at(
        s3d.material(s3d.box("leather_strap_top", 260, 18, 36), *LEATHER),
        x=-10,
        y=-18,
        z=GUITAR_Z + 470,
        ry=12,
    )
    strap_right = s3d.at(
        s3d.material(s3d.box("leather_strap_right", 36, 16, 340), *LEATHER),
        x=98,
        y=-28,
        z=GUITAR_Z + 170,
        ry=10,
    )
    parts.extend([strap_left, strap_top, strap_right])

    return s3d.assembly("inst_guitar_electric_stand", *parts)
