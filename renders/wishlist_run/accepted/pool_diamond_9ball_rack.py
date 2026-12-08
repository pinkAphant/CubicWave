"""Mahogany `walnut` (#6e3c28) 9-ball diamond rack seated at z=0 holding nine `glossy_plastic` (#e8c438) pool balls."""
import sand3d as s3d

WALNUT = ("walnut", "#6E3C28")
GOLD = ("glossy_plastic", "#E8C438")
BRASS = ("brass", "#D8A84E")

DIA = 57
PITCH = 59


def build():
    parts = []
    with s3d.facets(8):
        for i in range(3):
            row_y = -DIA + i * PITCH
            count = 3 - i
            for j in range(count):
                bx = (j - (count - 1) / 2) * PITCH
                parts.append(s3d.at(s3d.material(s3d.sphere(f"ball_{i}_{j}", DIA), *GOLD), x=bx, y=row_y, z=0))

    # Diamond rack frame seated at z=0
    frame_outer = s3d.at(s3d.material(s3d.box("rack_frame", 260, 340, 12), *WALNUT), z=0)
    frame_cut = s3d.at(s3d.box("rack_cut", 220, 300, 20), z=-4)
    parts.append(s3d.cut(frame_outer, frame_cut))
    return s3d.assembly("pool_diamond_9ball_rack", *parts)
