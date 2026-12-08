"""Stepped florist rose display stand with 9 galvanized buckets."""
import sand3d as s3d

METAL = ("painted_metal", "#262A30")
STEEL = ("steel", "#B0B8C0")
RED = ("fabric", "#C81E38")
PINK = ("fabric", "#F4B8C8")

WIDTH = 920
DEPTH = 680
HEIGHT = 1480


def build():
    parts = []
    # Three-tier A-frame rack (920 x 680 x 1480)
    for sx in (-440, 440):
        parts.append(s3d.at(s3d.material(s3d.box(f"side_frame_{sx}", 40, DEPTH, 40), *METAL), x=sx, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"side_post_f_{sx}", 40, 40, HEIGHT), *METAL), x=sx, y=-320, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"side_post_b_{sx}", 40, 40, HEIGHT), *METAL), x=sx, y=320, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("top_crossbar", WIDTH, 40, 40), *METAL), y=320, z=HEIGHT - 40))
    parts.append(s3d.at(s3d.material(s3d.box("mid_crossbar", WIDTH, 40, 40), *METAL), y=320, z=720))

    # 9 galvanized flower buckets packed with red and pink roses
    with s3d.facets(8):
        for row, (by, bz) in enumerate(((-220, 240), (0, 620), (220, 1000))):
            for col in range(3):
                bx = -280 + col * 280
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"bucket_{row}_{col}", 180, 220), *STEEL), x=bx, y=by, z=bz))
                parts.append(s3d.at(s3d.material(s3d.sphere(f"roses_{row}_{col}", 160), *(RED if (row + col) % 2 == 0 else PINK)), x=bx, y=by, z=bz + 180))

    return s3d.assembly("sd_flower_bouquet_stand_twelve_bucket_florist", *parts)
