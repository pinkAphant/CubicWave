"""Autonomous floor-robot inductive charging dock station."""
import sand3d as s3d

PLASTIC = ("plastic", "#282B30")
BLUE = ("painted_metal", "#385A78")
COPPER = ("copper", "#C67B48")
GREEN = ("light", "#44DD66")


def build():
    parts = []
    # Sloped plastic ramp apron (680 x 740 x 320)
    ramp = s3d.at(
        s3d.material(s3d.wedge("dock_ramp_apron", 680, 740, 120, top=680), *PLASTIC),
        z=0,
    )
    parts.append(ramp)

    # Vertical bumper tower at rear (+Y)
    tower = s3d.at(
        s3d.material(s3d.box("bumper_tower", 680, 120, 200), *BLUE),
        y=310,
        z=120,
    )
    parts.append(tower)

    # Twin copper contact blades
    for side, sx in [("left", -180), ("right", 180)]:
        blade = s3d.at(
            s3d.material(s3d.box(f"copper_blade_{side}", 44, 24, 110), *COPPER),
            x=sx,
            y=240,
            z=120,
        )
        parts.append(blade)

    # Green charge bar on tower front
    charge_bar = s3d.at(
        s3d.material(s3d.box("charge_status_bar", 420, 16, 28), *GREEN),
        y=244,
        z=260,
    )
    parts.append(charge_bar)

    return s3d.assembly("robotics_charging_dock_pad", *parts)
