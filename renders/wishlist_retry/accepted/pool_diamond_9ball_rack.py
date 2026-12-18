"""Mahogany `walnut` (#6e3c28) 9-ball diamond rack seated at z=0 holding nine `glossy_plastic` (#e8c438) pool balls."""
import sand3d as s3d

WALNUT = ("walnut", "#6E3C28")
GOLD = ("glossy_plastic", "#E8C438")
STEEL = ("brushed_steel", "#C4C9CE")

BALL_D = 57
PITCH = 58


def build():
    parts = []
    with s3d.facets(8):
        for i in range(3):
            y = (i - 1) * PITCH
            half = 2 - abs(i - 1)
            for j in range(half):
                x = (j - (half - 1) / 2.0) * PITCH
                parts.append(s3d.at(s3d.material(s3d.sphere(f"ball_{i}_{j}", BALL_D), *GOLD), x=x, y=y, z=0))

    # Diamond rack frame seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("rack_base", 260, 340, 12), *WALNUT), z=0))
    for sx in (-122, 122):
        parts.append(s3d.at(s3d.material(s3d.box(f"side_rail_{sx}", 16, 340, 52), *WALNUT), x=sx, z=12))
    for sy in (-162, 162):
        parts.append(s3d.at(s3d.material(s3d.box(f"end_rail_{sy}", 228, 16, 52), *WALNUT), y=sy, z=12))

    return s3d.assembly("pool_diamond_9ball_rack", *parts)
