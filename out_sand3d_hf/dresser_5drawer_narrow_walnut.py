"""Tall narrow walnut lingerie chest with five full box drawers and brass tabs."""
import sand3d as s3d

W, D, H = 640, 460, 1280
WALNUT = ("walnut", "#5A3A22")
BRASS = ("brass", "#CFA13E")


def _box(name, w, d, h, x=0, y=0, z=0, mat=WALNUT, bevel=0):
    ob = s3d.box(name, w, d, h)
    if bevel:
        ob = s3d.chamfer(ob, bevel)
    return s3d.at(s3d.material(ob, *mat), x=x, y=y, z=z)


def build():
    parts = []
    for sx, tx in ((-1, "l"), (1, "r")):
        for sy, ty in ((-1, "f"), (1, "b")):
            leg = s3d.loft(f"tapered_leg_{tx}{ty}",
                s3d.at(s3d.rect(32, 32), x=sx * 270, y=sy * 180, z=0),
                s3d.at(s3d.rect(44, 44), x=sx * 260, y=sy * 170, z=120))
            parts.append(s3d.material(leg, *WALNUT))
    left = _box("slim_left_carcass", 30, D, 1110, x=-305, z=120)
    right = _box("slim_right_carcass", 30, D, 1110, x=305, z=120)
    parts += [left, right,
              _box("chest_bottom", 580, D, 30, z=120),
              _box("chest_top", W, D, 50, z=1230, bevel=6),
              _box("walnut_back", 580, 20, 1080, y=220, z=150)]
    for zz in (350, 570, 790, 1010):
        parts.append(_box(f"drawer_divider_{zz}", 580, 420, 20, y=-10, z=zz))
    for i, z0 in enumerate((150, 370, 590, 810, 1030), 1):
        name = f"drawer_{i}"
        dparts = [
            _box(f"{name}_front", 600, 24, 200, y=-209, z=z0, bevel=4),
            _box(f"{name}_bottom", 540, 390, 14, y=5, z=z0 + 10),
            _box(f"{name}_back", 540, 16, 166, y=192, z=z0 + 24),
            _box(f"{name}_side_l", 18, 374, 166, x=-261, y=5, z=z0 + 24),
            _box(f"{name}_side_r", 18, 374, 166, x=261, y=5, z=z0 + 24),
            _box(f"{name}_brass_tab", 100, 18, 30, y=-221, z=z0 + 85,
                 mat=BRASS, bevel=5),
        ]
        drawer = s3d.group(f"{name}_group", *dparts)
        s3d.joint(name, drawer, on=s3d.bbox(left, "-Y-Z"),
                  kind="prismatic", axis="-Y", range=(0, 300))
        parts.append(drawer)
    return s3d.assembly("dresser_5drawer_narrow_walnut", *parts)
