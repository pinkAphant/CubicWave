"""5-string bluegrass resonator banjo resting upright in an A-frame floor stand."""
import sand3d as s3d

STEEL = ("steel", "#25282D")
RUBBER = ("rubber", "#1A1C20")
CHROME = ("chrome", "#D6DBE1")
CREAM = ("plastic", "#F3EFE4")
WALNUT = ("walnut", "#684226")
BIRCH = ("birch", "#D8B480")


def build():
    parts = []

    # Black steel A-frame floor stand at z=0 (360 x 340 x 980 mm)
    with s3d.facets(6):
        for sx in (-1, 1):
            leg_f = s3d.at(
                s3d.material(s3d.cylinder(f"stand_leg_f_{sx}", 16, 330), *STEEL),
                x=sx * 168,
                y=-154,
                z=8,
                rx=-28,
            )
            leg_b = s3d.at(
                s3d.material(s3d.cylinder(f"stand_leg_b_{sx}", 16, 330), *STEEL),
                x=sx * 168,
                y=154,
                z=8,
                rx=24,
            )
            runner = s3d.at(
                s3d.material(s3d.cylinder(f"stand_runner_{sx}", 14, 316), *STEEL),
                x=sx * 168,
                y=158,
                z=12,
                rx=90,
            )
            foot_f = s3d.at(
                s3d.material(s3d.cylinder(f"stand_foot_f_{sx}", 24, 20), *RUBBER),
                x=sx * 168,
                y=-158,
                z=0,
            )
            foot_b = s3d.at(
                s3d.material(s3d.cylinder(f"stand_foot_b_{sx}", 24, 20), *RUBBER),
                x=sx * 168,
                y=158,
                z=0,
            )
            arm = s3d.at(
                s3d.material(s3d.cylinder(f"stand_cradle_arm_{sx}", 20, 240), *RUBBER),
                x=sx * 95,
                y=135,
                z=74,
                rx=90,
            )
            parts.extend([leg_f, leg_b, runner, foot_f, foot_b, arm])

        cradle_bar = s3d.at(
            s3d.material(s3d.cylinder("stand_cradle_bar", 16, 336), *STEEL),
            x=-168,
            y=125,
            z=68,
            ry=90,
        )
        crossbar = s3d.at(
            s3d.material(s3d.cylinder("stand_crossbar", 18, 336), *STEEL),
            x=-168,
            y=20,
            z=295,
            ry=90,
        )
        back_pad = s3d.at(
            s3d.material(s3d.cylinder("stand_back_pad", 32, 110), *RUBBER),
            x=-55,
            y=24,
            z=295,
            ry=90,
        )
        parts.extend([cradle_bar, crossbar, back_pad])

    # Circular 330 mm dia chrome flanged rim, walnut resonator, cream drumhead
    with s3d.facets(12):
        resonator = s3d.at(
            s3d.material(s3d.cylinder("walnut_resonator", 330, 38), *WALNUT),
            x=0,
            y=30,
            z=245,
            rx=90,
        )
        chrome_rim = s3d.at(
            s3d.material(s3d.cylinder("chrome_rim", 316, 26), *CHROME),
            x=0,
            y=-4,
            z=245,
            rx=90,
        )
        drumhead = s3d.at(
            s3d.material(s3d.cylinder("cream_drumhead", 286, 12), *CREAM),
            x=0,
            y=-22,
            z=245,
            rx=90,
        )
        parts.extend([resonator, chrome_rim, drumhead])

    # Birch bridge & tailpiece
    bridge = s3d.at(
        s3d.material(s3d.box("birch_bridge", 64, 12, 16), *BIRCH),
        x=0,
        y=-36,
        z=195,
    )
    tailpiece = s3d.at(
        s3d.material(s3d.box("chrome_tailpiece", 38, 14, 70), *CHROME),
        x=0,
        y=-32,
        z=95,
    )
    parts.extend([bridge, tailpiece])

    # Slender walnut neck, 5th-string side peg, and ornate fiddle-cut headstock
    neck = s3d.at(
        s3d.material(s3d.box("walnut_neck", 38, 22, 460), *WALNUT),
        x=0,
        y=-10,
        z=395,
    )
    headstock = s3d.at(
        s3d.material(s3d.box("fiddle_headstock", 72, 20, 128), *WALNUT),
        x=0,
        y=-10,
        z=852,
    )
    parts.extend([neck, headstock])

    with s3d.facets(6):
        peg_5th = s3d.at(
            s3d.material(s3d.cylinder("fifth_string_peg", 10, 22), *CHROME),
            x=-36,
            y=-10,
            z=560,
            ry=90,
        )
        parts.append(peg_5th)
        for sx in (-1, 1):
            for i in range(2):
                px = -52 if sx < 0 else 30
                peg = s3d.at(
                    s3d.material(s3d.cylinder(f"tuning_peg_{sx}_{i}", 10, 22), *CHROME),
                    x=px,
                    y=-10,
                    z=885 + i * 44,
                    ry=90,
                )
                parts.append(peg)

    return s3d.assembly("inst_banjo_stand", *parts)
