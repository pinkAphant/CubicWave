"""Low-profile rolling under-car motor oil drain pan with perforated splash screen."""
import sand3d as s3d

BLACK = ("plastic", "#202226")
RUBBER = ("rubber", "#181A1D")
STEEL = ("steel", "#3C424A")
OIL = ("glossy_plastic", "#3A2210")
CHROME = ("chrome", "#D4DCE2")


def build():
    parts = []
    # 4 low rubber caster wheels at z=0..40 (ry=90 centers Z at z_arg)
    with s3d.facets(8):
        for wx in (-274, 250):
            for wy in (-340, 260):
                wheel = s3d.at(
                    s3d.material(s3d.cylinder(f"pan_caster_{wx}_{wy}", 40, 24), *RUBBER),
                    x=wx,
                    y=wy,
                    z=20,
                    ry=90,
                )
                parts.append(wheel)

    # Molded matte-black hollowed rectangular catch tank (580 x 780 x 140 mm) at z=40..180
    tank_outer = s3d.at(
        s3d.material(s3d.box("drain_pan_tank", 580, 780, 140), *BLACK),
        y=-60,
        z=40,
    )
    tank_cav = s3d.at(
        s3d.box("drain_pan_cavity", 520, 720, 100),
        y=-60,
        z=80,
    )
    tank = s3d.cut(tank_outer, tank_cav)
    parts.append(tank)

    # Glossy dark-brown oil surface + dark steel perforated splash screen
    oil_pool = s3d.at(
        s3d.material(s3d.box("drain_pan_oil_surface", 510, 710, 16), *OIL),
        y=-60,
        z=80,
    )
    splash_screen = s3d.at(
        s3d.material(s3d.box("drain_pan_splash_screen", 524, 724, 12), *STEEL),
        y=-60,
        z=120,
    )
    # Rear pour spout at +Y
    spout = s3d.at(
        s3d.material(s3d.box("drain_pan_pour_spout", 90, 90, 40), *BLACK),
        y=350,
        z=120,
    )
    parts.extend([oil_pool, splash_screen, spout])

    # Folding chrome tubular T-pull handle extending to y=+510 (total Y=960 mm)
    with s3d.facets(8):
        pull_shaft = s3d.at(
            s3d.material(s3d.cylinder("pan_pull_shaft", 22, 180), *CHROME),
            y=510,
            z=110,
            rx=90,
        )
        pull_tbar = s3d.at(
            s3d.material(s3d.cylinder("pan_pull_tbar", 24, 240), *CHROME),
            x=-120,
            y=498,
            z=110,
            ry=90,
        )
        parts.extend([pull_shaft, pull_tbar])

    return s3d.assembly("garage_oil_drain_pan_low", *parts)
