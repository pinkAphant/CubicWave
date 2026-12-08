"""Stylized low-poly tailgate ladder-golf toss game frame."""
import sand3d as s3d

WHITE = ("plastic", "#e8ecee")
RED = ("painted_metal", "#d83228")
DARK = ("painted_metal", "#23262a")


def build():
    parts = []
    # Three-rung PVC ladder-golf frame (680 x 920 x 1080)
    for sx in (-320, 320):
        for sy in (-440, 440):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 40, 40, 1080), *WHITE), x=sx, y=sy, z=0))
    for rz in (280, 560, 840):
        parts.append(s3d.at(s3d.material(s3d.box(f"rung_{rz}", 680, 36, 36), *RED), y=-440, z=rz))
    # Hanging bola balls
    with s3d.facets(8):
        for i, bx in enumerate((-180, 0, 180)):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"bola_{i}", 90), *DARK), x=bx, y=-440, z=120))
    return s3d.assembly("ev_tailgate_games_ladder_toss_frame", *parts)
