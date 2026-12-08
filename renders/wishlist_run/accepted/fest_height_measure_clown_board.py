"""Weighted steel-base carnival height-measure board with clown-hand bar."""
import sand3d as s3d

STEEL = ("steel", "#22252A")
OAK = ("oak", "#FACC15")
RED = ("painted_metal", "#DC2626")
WHITE = ("painted_metal", "#F8FAFC")


def build():
    parts = []
    # Weighted steel base at z=0
    base = s3d.at(s3d.material(s3d.box("height_sign_base", 620, 420, 48), *STEEL), z=0)
    parts.append(base)

    # Painted oak ruler-scale board (620 x 42 x 1572 at z=48..1620)
    board = s3d.at(s3d.material(s3d.box("oak_ruler_board", 620, 42, 1572), *OAK), y=100, z=48)
    parts.append(board)

    # Ruler tick marks on front face (-Y)
    for i in range(1, 10):
        tick = s3d.at(
            s3d.material(s3d.box(f"ruler_tick_{i}", 120 if i % 2 == 0 else 70, 12, 16), *STEEL),
            x=-220,
            y=73,
            z=120 + i * 150,
        )
        parts.append(tick)

    # Outstretched clown-hand height bar projecting forward at z=1240
    arm = s3d.at(s3d.material(s3d.box("clown_hand_arm", 240, 220, 44), *RED), x=120, y=-20, z=1240)
    palm = s3d.at(s3d.material(s3d.box("clown_hand_palm", 140, 120, 56), *WHITE), x=240, y=-120, z=1232)
    parts.extend([arm, palm])

    return s3d.assembly("fest_height_measure_clown_board", *parts)
