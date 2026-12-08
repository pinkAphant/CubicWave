"""Twin Archery Range Frame 1680x620x1620 mm seated at z=0: pine timber gantry
suspending two square straw target mats with red pennant flags."""
import sand3d as s3d

PINE = ("pine", "#9a7044")
SAND = ("sand", "#d4b878")
RED = ("fabric", "#c82828")

W, D, H = 1680, 620, 1620


def build():
    parts = []
    for sx in (-1, 1):
        parts.append(s3d.material(s3d.at(s3d.box(f"post_{sx}", 90, 90, H),
                                          x=sx * (W / 2 - 45), z=0), *PINE))
    parts.append(s3d.material(s3d.at(s3d.box("gantry_beam", W, 120, 100), z=H - 100), *PINE))
    parts.append(s3d.material(s3d.at(s3d.box("tie_rail", W - 180, 60, 60), z=1100), *PINE))
    for sx in (-1, 1):
        parts.append(s3d.material(s3d.at(s3d.box(f"strap_{sx}", 30, 30, 220),
                                          x=sx * 420, z=1300), *PINE))
        parts.append(s3d.material(s3d.at(s3d.box(f"target_mat_{sx}", 560, 60, 560),
                                          x=sx * 420, z=740), *SAND))
        parts.append(s3d.material(s3d.at(s3d.box(f"pennant_{sx}", 120, 16, 120),
                                          x=sx * 420, y=-40, z=1180), *RED))
    return s3d.assembly("training_twin_range_frame", *parts)
