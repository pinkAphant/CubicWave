"""Stand-up paddleboard resting on twin folding sawhorse cradles with carbon paddle."""
import sand3d as s3d

BOARD_BLUE = ("glossy_plastic", "#38B6FF")
BOARD_WHITE = ("glossy_plastic", "#F4F4F0")
PAD_BLACK = ("foam", "#23262C")
STAND_WHT = ("plastic", "#F4F4F0")
PADDLE_BLK = ("plastic", "#1E2024")


def build():
    parts = []
    # Twin folding sawhorse cradles at z=0..220
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"cradle_base_{sx}", 120, 580, 24), *STAND_WHT), x=sx * 340, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"cradle_up_{sx}", 48, 48, 196), *STAND_WHT), x=sx * 340, z=24))
        parts.append(s3d.at(s3d.material(s3d.box(f"cradle_arm_{sx}", 110, 220, 24), *STAND_WHT), x=sx * 340, z=220))

    # Glossy blue-and-white SUP board (860 x 260 x 48) resting on cradles at z=244..292
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("sup_board", 260, 860), *BOARD_BLUE), x=-430, z=268, ry=90))
        parts.append(s3d.at(s3d.material(s3d.box("traction_pad", 620, 200, 16), *PAD_BLACK), x=0, z=292))

    # Carbon paddle resting across the board
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("paddle_shaft", 28, 720), *PADDLE_BLK), x=-360, y=140, z=320, ry=90))
        parts.append(s3d.at(s3d.material(s3d.box("paddle_blade", 220, 12, 90), *PADDLE_BLK), x=320, y=140, z=300))

    return s3d.assembly("hobby_standup_paddleboard_stand", *parts)
