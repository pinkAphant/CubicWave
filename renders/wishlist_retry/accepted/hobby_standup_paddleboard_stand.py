"""Stand-up paddleboard resting horizontally on twin folding sawhorse cradles with carbon paddle."""
import sand3d as s3d

BOARD = ("glossy_plastic", "#38B6FF")
TRIM = ("glossy_plastic", "#F4F4F0")
PAD = ("foam", "#23262C")
STAND = ("plastic", "#1E2024")
PADDLE = ("plastic", "#2A2E34")


def build():
    parts = []
    # Twin folding sawhorse cradles at z=0..180
    for sx in (-480, 480):
        parts.append(s3d.at(s3d.material(s3d.box(f"cradle_base_{sx}", 60, 580, 24), *STAND), x=sx, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"cradle_up_{sx}", 44, 44, 156), *STAND), x=sx, y=-220, z=24))
        parts.append(s3d.at(s3d.material(s3d.box(f"cradle_dn_{sx}", 44, 44, 156), *STAND), x=sx, y=220, z=24))
        parts.append(s3d.at(s3d.material(s3d.box(f"cradle_crest_{sx}", 56, 520, 24), *STAND), x=sx, z=180))

    # Glossy blue-and-white SUP board resting on cradles at z=204..294
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("sup_board", 220, 1720), *BOARD), x=-860, z=249, ry=90))
        parts.append(s3d.at(s3d.material(s3d.sphere("sup_nose", 220), *TRIM), x=860, z=249))
        parts.append(s3d.at(s3d.material(s3d.sphere("sup_tail", 220), *BOARD), x=-860, z=249))

    # Black foam traction pad on top of board
    parts.append(s3d.at(s3d.material(s3d.box("traction_pad", 1080, 420, 16), *PAD), x=-40, z=352))

    # Carbon paddle resting across the board
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("paddle_shaft", 28, 1480), *STAND), x=-740, y=120, z=374, ry=90))
        parts.append(s3d.at(s3d.material(s3d.box("paddle_blade", 320, 160, 18), *PADDLE), x=740, y=120, z=368))
        parts.append(s3d.at(s3d.material(s3d.box("paddle_grip", 140, 36, 36), *PADDLE), x=-740, y=120, z=368))

    return s3d.assembly("hobby_standup_paddleboard_stand", *parts)
