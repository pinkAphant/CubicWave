"""Benchtop motorized copper wire stripper with side drive motor and T-handle."""
import sand3d as s3d

STEEL = ("steel", "#3C4044")
BLUE = ("painted_metal", "#2E5888")
BRUSHED = ("brushed_steel", "#9CA2A8")
CHROME = ("chrome", "#D8DEE4")


def build():
    parts = []
    # Steel base plate (520 x 440 x 24 at z=0)
    base_plate = s3d.at(s3d.material(s3d.box("base_plate", 520, 440, 24), *STEEL), z=0)
    parts.append(base_plate)

    # Side-mounted electric drive motor (200 x 160 x 180 at x=160, z=24)
    motor = s3d.at(s3d.material(s3d.box("drive_motor", 200, 160, 180), *BLUE), x=160, z=24)
    parts.append(motor)

    # Twin vertical guide rollers (d=48, h=280 at x=-180, y=+-120, z=24)
    with s3d.facets(12):
        for side, ry in [("left", -120), ("right", 120)]:
            roller = s3d.at(s3d.material(s3d.cylinder(f"guide_roller_{side}", 48, 280), *BRUSHED), x=-180, y=ry, z=24)
            parts.append(roller)

    # Top T-handle blade tensioner screw (z=240..480)
    tensioner_post = s3d.at(s3d.material(s3d.box("tensioner_post", 32, 32, 216), *BRUSHED), x=-180, y=0, z=240)
    with s3d.facets(12):
        tensioner_bar = s3d.at(s3d.material(s3d.cylinder("t_handle_bar", 24, 160), *CHROME), x=-180, y=-80, z=468, rx=90)
    parts.extend([tensioner_post, tensioner_bar])

    return s3d.assembly("recycler_copper_wire_stripper", *parts)
