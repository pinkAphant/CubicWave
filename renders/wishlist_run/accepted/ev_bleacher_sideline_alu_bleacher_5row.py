"""5-row braced aluminium sideline bleacher with footboards and side rails."""
import sand3d as s3d

STEEL = ("steel", "#454B52")
ALU = ("aluminium", "#C8D0D8")
DARK = ("painted_metal", "#252A30")

WIDTH = 2800
DEPTH = 2400
HEIGHT = 1580


def build():
    parts = []
    for sx in (-1260, 0, 1260):
        for sy in (-1000, 0, 1000):
            parts.append(s3d.at(s3d.material(s3d.box(f"bleacher_leg_{sx}_{sy}", 70, 70, 1320), *STEEL), x=sx, y=sy, z=0))
    for row in range(5):
        y = -900 + row * 450
        z = 220 + row * 220
        parts.append(s3d.at(s3d.material(s3d.box(f"seat_plank_{row}", WIDTH - 160, 360, 45), *ALU), y=y, z=z))
        parts.append(s3d.at(s3d.material(s3d.box(f"footboard_{row}", WIDTH - 160, 35, 35), *DARK), y=y - 190, z=z - 70))
        parts.append(s3d.at(s3d.material(s3d.box(f"aisle_step_{row}", 300, 420, 45), *ALU), x=1200, y=y, z=z - 110))
    for sx in (-1320, 1320):
        parts.append(s3d.at(s3d.material(s3d.box(f"side_rail_{sx}", 45, DEPTH, 45), *STEEL), x=sx, z=HEIGHT - 45))
        for sy in (-1000, 0, 1000):
            parts.append(s3d.at(s3d.material(s3d.box(f"rail_post_{sx}_{sy}", 45, 45, 260), *STEEL), x=sx, y=sy, z=1320))
    return s3d.assembly("ev_bleacher_sideline_alu_bleacher_5row", *parts)
