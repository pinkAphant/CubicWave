"""Slanted cedar-slat Adirondack patio lounge chair (780x880x920mm)."""
import sand3d as s3d

OAK = ("oak", "#B5733A")
DARK_OAK = ("oak", "#8A5228")


def build():
    parts = []
    # Front legs (z=0..420)
    for sx in (-320, 320):
        parts.append(s3d.at(s3d.material(s3d.box(f"front_leg_{sx}", 48, 48, 420), *OAK), x=sx, y=-320, z=0))
    # Rear legs (z=0..420)
    for sx in (-320, 320):
        parts.append(s3d.at(s3d.material(s3d.box(f"rear_leg_{sx}", 48, 48, 420), *OAK), x=sx, y=280, z=0))
    # Side seat rails connecting front and rear legs
    for sx in (-320, 320):
        parts.append(s3d.at(s3d.material(s3d.box(f"seat_rail_{sx}", 48, 640, 40), *OAK), x=sx, y=-20, z=380))
    # Seat slats (z=420..460)
    for i in range(5):
        sy = -280 + i * 120
        parts.append(s3d.at(s3d.material(s3d.box(f"seat_slat_{i}", 680, 96, 40), *OAK), x=0, y=sy, z=420))
    # Armrests (z=600..640)
    for sx in (-340, 340):
        parts.append(s3d.at(s3d.material(s3d.box(f"armrest_{sx}", 100, 680, 40), *OAK), x=sx, y=-40, z=600))
        parts.append(s3d.at(s3d.material(s3d.box(f"arm_post_f_{sx}", 40, 40, 180), *OAK), x=sx, y=-320, z=420))
        parts.append(s3d.at(s3d.material(s3d.box(f"arm_post_b_{sx}", 40, 40, 180), *OAK), x=sx, y=240, z=420))
    # Backrest posts (z=420..920)
    for sx in (-320, 320):
        parts.append(s3d.at(s3d.material(s3d.box(f"back_post_{sx}", 48, 48, 500), *OAK), x=sx, y=280, z=420))
    # Fanned backrest slats (z=480..920)
    for i in range(5):
        sx = -240 + i * 120
        parts.append(s3d.at(s3d.material(s3d.box(f"back_slat_{i}", 96, 32, 440), *OAK), x=sx, y=280, z=480))
    # Top backrest rail (z=880..920)
    parts.append(s3d.at(s3d.material(s3d.box("back_top_rail", 680, 40, 40), *DARK_OAK), x=0, y=280, z=880))
    return s3d.assembly("cozy_adirondack_chair_cedar", *parts)
