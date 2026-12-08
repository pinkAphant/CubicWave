"""Double-sided louvered nut-and-bolt bin rack 940x420x1580 mm."""
import sand3d as s3d

STEEL = ("steel", "#383C42")
BLUE = ("plastic", "#2E5896")
RED = ("plastic", "#C82824")
AMBER = ("plastic", "#E4A424")


def _bin(name, x, y, z, mat):
    outer = s3d.at(s3d.material(s3d.box(name, 220, 150, 120), *mat), x=x, y=y, z=z)
    cavity = s3d.at(s3d.box(name + "_cav", 196, 130, 104), x=x, y=y, z=z + 16)
    return s3d.cut(outer, cavity)


def build():
    parts = []
    # A-frame steel stand: two end frames + center spine
    for sx in (-440, 440):
        parts.append(s3d.at(s3d.material(s3d.box(f"end_post_f_{sx}", 40, 40, 1580), *STEEL), x=sx, y=-190, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"end_post_b_{sx}", 40, 40, 1580), *STEEL), x=sx, y=190, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"end_foot_{sx}", 40, 420, 40), *STEEL), x=sx, y=0, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("center_spine", 920, 40, 1580), *STEEL), x=0, y=0, z=0))
    # Louvered shelf rails front and back
    for sy in (-190, 190):
        for z in (200, 560, 920, 1280):
            parts.append(s3d.at(s3d.material(s3d.box(f"rail_{sy}_{z}", 920, 40, 30), *STEEL), x=0, y=sy, z=z))
    # Open-front storage bins on both faces
    mats = [BLUE, RED, AMBER]
    for i, z in enumerate((230, 590, 950, 1310)):
        for j, x in enumerate((-300, 0, 300)):
            for sy in (-115, 115):
                parts.append(_bin(f"bin_{i}_{j}_{sy}", x, sy, z, mats[(i + j) % 3]))
    return s3d.assembly("bench_louvered_parts_bin_rack", *parts)
