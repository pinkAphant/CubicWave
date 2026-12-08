"""Freestanding wooden vertical surfboard rack holding three shortboards."""
import sand3d as s3d

PINE = ("pine", "#c6935a")
FOAM_WHITE = ("glossy_plastic", "#f4f4f0")
FOAM_BLUE = ("glossy_plastic", "#42b8ff")
FOAM_YELLOW = ("glossy_plastic", "#ffca3a")
RUBBER = ("rubber", "#22252a")

WIDTH = 820
DEPTH = 560
HEIGHT = 1280


def build():
    parts = []
    # Wooden base plinth (820 x 560 x 48 at z=0)
    base = s3d.at(s3d.material(s3d.box("rack_base_plinth", WIDTH, DEPTH, 48), *PINE), z=0)
    parts.append(base)

    # Two side upright posts (z=48..1280)
    for side, sx in [("left", -380), ("right", 380)]:
        post = s3d.at(s3d.material(s3d.box(f"rack_post_{side}", 60, 60, HEIGHT - 48), *PINE), x=sx, y=120, z=48)
        parts.append(post)

    # Horizontal padded crossbars at z=320 and z=960
    for idx, bz in enumerate([320, 960]):
        crossbar = s3d.at(s3d.material(s3d.box(f"rack_crossbar_{idx}", 700, 48, 48), *PINE), y=120, z=bz)
        parts.append(crossbar)
        for side, sx in [("left", -220), ("right", 220)]:
            pad = s3d.at(s3d.material(s3d.box(f"rack_pad_{idx}_{side}", 120, 80, 60), *RUBBER), x=sx, y=120, z=bz - 6)
            parts.append(pad)

    # Three vertical surfboards with fins
    board_specs = [
        ("white", -220, FOAM_WHITE, 1220),
        ("blue", 0, FOAM_BLUE, 1280),
        ("yellow", 220, FOAM_YELLOW, 1160),
    ]
    with s3d.facets(8):
        for bname, bx, mat, bh in board_specs:
            board = s3d.at(s3d.material(s3d.cylinder(f"surfboard_{bname}", 240, 36), *mat), x=bx, y=-40, z=48)
            parts.append(board)
            fin = s3d.at(s3d.material(s3d.box(f"surfboard_fin_{bname}", 16, 80, 120), *mat), x=bx, y=-40, z=48)
            parts.append(fin)

    return s3d.assembly("hobby_surfboard_rack_3board", *parts)
