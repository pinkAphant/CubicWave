"""Upright rolling 18-gallon waste-oil drain caddy with telescoping standpipe and funnel."""
import sand3d as s3d

RED = ("painted_metal", "#C42E28")
CHROME = ("chrome", "#D4DCE2")
BLACK = ("plastic", "#24282C")
RUBBER = ("rubber", "#1E2024")
SIGHT = ("glass", "#D8E4EC")


def build():
    parts = []
    # Base axle/wheel chassis at z=0..140 (ry=90 centers Z at z_arg)
    with s3d.facets(8):
        for wx in (-260, 226):
            wheel = s3d.at(
                s3d.material(s3d.cylinder(f"caddy_rear_wheel_{wx}", 140, 34), *RUBBER),
                x=wx,
                y=140,
                z=70,
                ry=90,
            )
            parts.append(wheel)
        for cx in (-175, 145):
            caster = s3d.at(
                s3d.material(s3d.cylinder(f"caddy_front_caster_{cx}", 76, 30), *RUBBER),
                x=cx,
                y=-222,
                z=38,
                ry=90,
            )
            parts.append(caster)

    chassis = s3d.at(
        s3d.material(s3d.box("caddy_chassis_base", 460, 460, 30), *BLACK),
        y=-20,
        z=60,
    )
    parts.append(chassis)

    # Cylindrical red pressurized reservoir drum (d=440, h=660 mm, facets(14))
    with s3d.facets(14):
        drum = s3d.at(
            s3d.material(s3d.cylinder("caddy_reservoir_drum", 440, 660), *RED),
            z=90,
        )
        # Wide black plastic conical oil catch funnel (d=420, h=140 mm, facets(14))
        funnel = s3d.at(
            s3d.material(s3d.cone("caddy_catch_funnel", 110, 140, d2=420), *BLACK),
            z=1280,
        )
        parts.extend([drum, funnel])

    # Telescoping chrome vertical standpipe (z=750..1280)
    with s3d.facets(8):
        standpipe = s3d.at(
            s3d.material(s3d.cylinder("caddy_standpipe_chrome", 46, 530), *CHROME),
            z=750,
        )
        # Clear fluid level sight-tube on front (-Y)
        sight_tube = s3d.at(
            s3d.material(s3d.cylinder("caddy_sight_tube", 20, 480), *SIGHT),
            y=-224,
            z=180,
        )
        # Tubular push handle connected to drum at back (+Y, total Y=520)
        for side, hx in [("left", -120), ("right", 120)]:
            post = s3d.at(
                s3d.material(s3d.cylinder(f"caddy_handle_{side}", 24, 240), *CHROME),
                x=hx,
                y=170,
                z=720,
            )
            arm = s3d.at(
                s3d.material(s3d.cylinder(f"caddy_handle_arm_{side}", 24, 96), *CHROME),
                x=hx,
                y=260,
                z=950,
                rx=90,
            )
            parts.extend([post, arm])
        handle_bar = s3d.at(
            s3d.material(s3d.cylinder("caddy_handle_bar", 26, 360), *CHROME),
            x=-180,
            y=247,
            z=950,
            ry=90,
        )
        parts.extend([standpipe, sight_tube, handle_bar])

    return s3d.assembly("garage_oil_drain_caddy", *parts)
