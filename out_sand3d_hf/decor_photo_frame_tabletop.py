"""Standing tabletop 5x7 oak desk photo frame with hinged rear easel kick-leg."""
import math
import sand3d as s3d

OAK = ("oak", "#AD7F4C")
PHOTO = ("plastic", "#E8D7C8")
GLASS = ("glass", "#DCF0F4")
EASEL = ("plastic", "#2C3036")

WIDTH = 164
H_FRAME = 214
FRAME_T = 18
BORDER = 18
TILT_DEG = 12


def _tilted_pos(y_local, z_local):
    rad = math.radians(TILT_DEG)
    return (
        round(y_local * math.cos(rad) + z_local * math.sin(rad), 2),
        round(-y_local * math.sin(rad) + z_local * math.cos(rad), 2),
    )


def build():
    inner_w = WIDTH - 2 * BORDER
    inner_h = H_FRAME - 2 * BORDER

    # Tilt frame back 12 deg (rx=-TILT_DEG) around bottom-center
    left_stile = s3d.at(
        s3d.material(s3d.box("left_stile", BORDER, FRAME_T, H_FRAME), *OAK),
        x=-(WIDTH // 2 - BORDER // 2),
        z=0,
        rx=-TILT_DEG,
    )
    right_stile = s3d.at(
        s3d.material(s3d.box("right_stile", BORDER, FRAME_T, H_FRAME), *OAK),
        x=(WIDTH // 2 - BORDER // 2),
        z=0,
        rx=-TILT_DEG,
    )
    bottom_rail = s3d.at(
        s3d.material(s3d.box("bottom_rail", inner_w, FRAME_T, BORDER), *OAK),
        z=0,
        rx=-TILT_DEG,
    )
    ty, tz = _tilted_pos(0, H_FRAME - BORDER)
    top_rail = s3d.at(
        s3d.material(s3d.box("top_rail", inner_w, FRAME_T, BORDER), *OAK),
        y=ty,
        z=tz,
        rx=-TILT_DEG,
    )

    gy, gz = _tilted_pos(-5, BORDER)
    glass_pane = s3d.at(
        s3d.material(s3d.box("glass_pane", inner_w, 4, inner_h), *GLASS),
        y=gy,
        z=gz,
        rx=-TILT_DEG,
    )
    py, pz = _tilted_pos(4, BORDER + 4)
    photo_panel = s3d.at(
        s3d.material(s3d.box("photo_panel", inner_w - 8, 10, inner_h - 8), *PHOTO),
        y=py,
        z=pz,
        rx=-TILT_DEG,
    )
    by, bz = _tilted_pos(13, 12)
    backing_board = s3d.at(
        s3d.material(s3d.box("backing_board", WIDTH - 20, 10, H_FRAME - 24), *EASEL),
        y=by,
        z=bz,
        rx=-TILT_DEG,
    )

    # Rear easel kick-leg propped behind at z=0, reaching y=101 (total depth ~110 mm)
    easel_leg = s3d.at(
        s3d.material(s3d.box("easel_leg", 32, 12, 152), *EASEL),
        y=95,
        z=0,
        rx=23,
    )
    easel_leg = s3d.at(easel_leg, z=0)

    hinge = s3d.joint(
        "easel_hinge",
        easel_leg,
        on=s3d.bbox(backing_board, "+Y"),
        kind="revolute",
        axis="X",
        range=(0, 35),
    )

    return s3d.assembly(
        "decor_photo_frame_tabletop",
        left_stile,
        right_stile,
        bottom_rail,
        top_rail,
        glass_pane,
        photo_panel,
        backing_board,
        hinge,
    )
