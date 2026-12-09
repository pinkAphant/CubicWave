"""Wall/tabletop wooden table-tennis rack holding 4 paddles and 6 ping-pong balls."""
import sand3d as s3d

OAK = ("oak", "#9C6B3B")
RUBBER_RED = ("rubber", "#D42626")
RUBBER_BLK = ("rubber", "#1E2024")
BALL_WHITE = ("plastic", "#F6F6F2")
BALL_ORG = ("plastic", "#FF924C")


def build():
    parts = []
    # Slotted oak rack base (280 x 140 x 24 at z=0)
    rack_base = s3d.at(s3d.material(s3d.box("rack_base", 280, 140, 24), *OAK), z=0)
    rack_back = s3d.at(s3d.material(s3d.box("rack_back", 280, 24, 236), *OAK), y=58, z=24)
    parts.extend([rack_base, rack_back])

    # 4 table-tennis paddles standing in slots
    with s3d.facets(8):
        for i, (px, mat) in enumerate(((-96, RUBBER_RED), (-32, RUBBER_BLK), (32, RUBBER_RED), (96, RUBBER_BLK))):
            handle = s3d.at(s3d.material(s3d.cylinder(f"paddle_handle_{i}", 22, 96), *OAK), x=px, y=-10, z=24)
            blade = s3d.at(s3d.material(s3d.cylinder(f"paddle_blade_{i}", 110, 14), *mat), x=px, y=-10, z=110)
            parts.extend([handle, blade])

        # 6 ping-pong balls (40 mm dia) resting in front of rack
        for i in range(6):
            bx = -100 + i * 40
            mat = BALL_WHITE if i % 2 == 0 else BALL_ORG
            ball = s3d.at(s3d.material(s3d.sphere(f"ping_pong_ball_{i}", 40), *mat), x=bx, y=-50, z=24)
            parts.append(ball)

    return s3d.assembly("hobby_ping_pong_paddle_rack", *parts)
