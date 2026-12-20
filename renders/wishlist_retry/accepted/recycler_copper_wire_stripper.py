"""Benchtop motorized copper wire stripper with side drive motor and twin guide rollers."""
import sand3d as s3d

STEEL = ("steel", "#3C4044")
BLUE = ("painted_metal", "#2E5888")
BRUSHED = ("brushed_steel", "#9CA2A8")
BRASS = ("brass", "#D6A84C")


def build():
    parts = []
    # Steel base plate (520 x 440 x 24 at z=0)
    base_plate = s3d.at(s3d.material(s3d.box("base_plate", 520, 440, 24), *STEEL), z=0)
    parts.append(base_plate)

    # Side-mounted electric drive motor on left (-X)
    motor_mount = s3d.at(s3d.material(s3d.box("motor_mount", 120, 140, 120), *STEEL), x=-180, y=40, z=24)
    with s3d.facets(12):
        motor_body = s3d.at(
            s3d.material(s3d.cylinder("drive_motor", 110, 180), *BLUE),
            x=-220, y=40, z=120, ry=90,
        )
    parts.extend([motor_mount, motor_body])

    # Twin vertical guide rollers on right (+X)
    for side, rx in [("left", 170), ("right", 230)]:
        with s3d.facets(12):
            roller = s3d.at(
                s3d.material(s3d.cylinder(f"guide_roller_{side}", 36, 220), *BRUSHED),
                x=rx, y=-60, z=24,
            )
        parts.append(roller)

    # Central stripper housing + top T-handle blade tensioner screw
    housing = s3d.at(s3d.material(s3d.box("stripper_housing", 160, 180, 220), *BLUE), x=20, y=20, z=24)
    with s3d.facets(12):
        tensioner_screw = s3d.at(
            s3d.material(s3d.cylinder("tensioner_screw", 20, 140), *BRUSHED),
            x=20, y=20, z=244,
        )
        t_handle = s3d.at(
            s3d.material(s3d.cylinder("t_handle_bar", 24, 160), *BRASS),
            x=-60, y=20, z=384, ry=90,
        )
    parts.extend([housing, tensioner_screw, t_handle])

    return s3d.assembly("recycler_copper_wire_stripper", *parts)
