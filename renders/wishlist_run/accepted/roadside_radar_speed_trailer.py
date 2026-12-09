"""Towable roadside radar speed-display trailer with amber digit matrix."""
import sand3d as s3d

YELLOW = ("painted_metal", "#D89A24")
WHITE = ("painted_metal", "#EAE8E0")
DARK = ("painted_metal", "#22252A")
AMBER = ("light", "#FFAA28")
RUBBER = ("rubber", "#1C1E22")
STEEL = ("steel", "#454A52")


def build():
    parts = []
    # Single-axle trailer chassis, tongue, and wheels
    parts.append(s3d.at(s3d.material(s3d.box("trailer_chassis", 1480, 2240, 120), *YELLOW), z=220))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("trailer_wheel_l", 420, 120), *RUBBER), x=-740, y=120, z=210, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("trailer_wheel_r", 420, 120), *RUBBER), x=740, y=120, z=210, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tow_jack_foot", 160, 40), *STEEL), y=-1040, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("tow_tongue", 80, 620, 80), *YELLOW), y=-1380, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("tow_post", 80, 80, 320), *YELLOW), y=-1040, z=40))

    # Main yellow cabinet housing radar and display
    parts.append(s3d.at(s3d.material(s3d.box("radar_cabinet", 1120, 420, 1480), *YELLOW), y=120, z=340))
    parts.append(s3d.at(s3d.material(s3d.box("radar_faceplate", 1020, 40, 1360), *DARK), y=-95, z=400))

    # White speed sign board
    parts.append(s3d.at(s3d.material(s3d.box("speed_sign_board", 920, 40, 420), *WHITE), y=-120, z=1320))

    # Amber LED digit matrix panel
    parts.append(s3d.at(s3d.material(s3d.box("digit_matrix_panel", 860, 40, 560), *DARK), y=-120, z=520))
    for i in range(4):
        parts.append(s3d.at(s3d.material(s3d.box(f"digit_bar_{i}", 140, 20, 220), *AMBER), x=-270 + i * 180, y=-145, z=690))

    # Solar panel on top
    parts.append(s3d.at(s3d.material(s3d.box("solar_panel", 1040, 480, 40), *DARK), y=120, z=1820, rx=-18))

    return s3d.assembly("roadside_radar_speed_trailer", *parts)
