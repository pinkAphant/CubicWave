"""Beach treasure-hunting metal detector resting on a wall/floor stand."""
import sand3d as s3d

RUBBER = ("rubber", "#1E2024")
ALU = ("aluminium", "#C8D0D8")
POD = ("plastic", "#23262C")
LCD = ("light", "#38E89E")


def build():
    parts = []
    # 11-inch DD search coil seated at z=0
    with s3d.facets(12):
        coil = s3d.at(
            s3d.material(s3d.tube("dd_search_coil", 280, 220, 48), *RUBBER),
            x=0,
            y=-120,
            z=0,
        )
        parts.append(coil)

    # S-shaft aluminium stem rising from coil to control pod
    shaft_low = s3d.at(
        s3d.material(s3d.box("s_shaft_lower", 24, 24, 420), *ALU),
        x=0,
        y=-120,
        z=48,
    )
    shaft_mid = s3d.at(
        s3d.material(s3d.box("s_shaft_bridge", 24, 220, 24), *ALU),
        x=0,
        y=-10,
        z=468,
    )
    shaft_up = s3d.at(
        s3d.material(s3d.box("s_shaft_upper", 24, 24, 520), *ALU),
        x=0,
        y=100,
        z=492,
    )
    parts.extend([shaft_low, shaft_mid, shaft_up])

    # Control pod with LCD screen and handle grip
    pod = s3d.at(
        s3d.material(s3d.box("control_pod", 110, 64, 160), *POD),
        x=0,
        y=100,
        z=1012,
    )
    lcd = s3d.at(
        s3d.material(s3d.box("lcd_screen", 76, 12, 56), *LCD),
        x=0,
        y=64,
        z=1080,
    )
    grip = s3d.at(
        s3d.material(s3d.box("handle_grip", 34, 34, 180), *RUBBER),
        x=0,
        y=100,
        z=832,
    )
    parts.extend([pod, lcd, grip])

    return s3d.assembly("hobby_metal_detector_stand", *parts)
