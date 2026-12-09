"""Overhead monorail inspection gantry robot with pan-tilt camera and floodlight."""
import sand3d as s3d

STEEL = ("steel", "#45494E")
GOLD = ("painted_metal", "#D4A624")
DARK = ("painted_metal", "#23262A")
LIGHT = ("light", "#88EEFF")


def build():
    parts = []
    # Twin I-beam carriage rollers at z=620..740 (width 1200 mm)
    for side, sx in [("left", -580), ("right", 580)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"roller_web_{side}", 40, 120, 120), *STEEL), x=sx, z=620))
        parts.append(s3d.at(s3d.material(s3d.box(f"roller_flange_{side}", 40, 160, 16), *STEEL), x=sx, z=620))
        parts.append(s3d.at(s3d.material(s3d.box(f"roller_cap_{side}", 40, 160, 16), *STEEL), x=sx, z=724))

    # Motorized trolley suspended below rollers
    parts.append(s3d.at(s3d.material(s3d.box("trolley_housing", 320, 220, 140), *GOLD), z=480))
    parts.append(s3d.at(s3d.material(s3d.box("trolley_drop", 120, 120, 60), *DARK), z=420))

    # Pan-tilt thermal camera + floodlight
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pan_tilt_cam", 90, 110), *DARK), x=-60, z=320))
        parts.append(s3d.at(s3d.material(s3d.cylinder("floodlight_lens", 76, 24), *LIGHT), x=60, z=320))

    return s3d.assembly("robotics_rail_gantry_bot", *parts)
