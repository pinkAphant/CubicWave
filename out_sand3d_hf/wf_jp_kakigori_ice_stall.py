"""Japanese festival kakigori shaved-ice stall with hand-crank shaver and noren banner (1450x820x2150mm)."""
import sand3d as s3d

PINE = ("pine", "#C49B63")
BLUE = ("painted_metal", "#3888C4")
FABRIC = ("fabric", "#F4F4F4")
GLASS = ("glass", "#D8F2F8")
RED = ("plastic", "#E03848")
GREEN = ("plastic", "#38B858")
YELLOW = ("plastic", "#F4C838")
STEEL = ("steel", "#343A40")


def build():
    parts = []
    # Four corner timber posts (1450x820x2150)
    for sx in (-685, 685):
        for sy in (-370, 370):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 70, 70, 2030), *PINE), x=sx, y=sy, z=0))

    # Open counter box and top counter slab
    parts.append(s3d.at(s3d.material(s3d.box("counter_front", 1300, 32, 820), *PINE), y=-370, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("counter_side_l", 32, 670, 820), *PINE), x=-670, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("counter_side_r", 32, 670, 820), *PINE), x=670, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("counter_top", 1450, 820, 44), *PINE), z=820))

    # Sloped pitched roof and hanging noren banner
    parts.append(s3d.at(s3d.material(s3d.wedge("stall_roof", 1450, 820, 120, top=420), *PINE), z=2030))
    for i in range(3):
        parts.append(s3d.at(s3d.material(s3d.box(f"noren_panel_{i}", 390, 18, 340), *FABRIC), x=-420 + i * 420, y=-380, z=1690))

    # Hand-crank blue ice shaver on left counter
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.box("shaver_base", 240, 240, 36), *BLUE), x=-360, z=864))
        parts.append(s3d.at(s3d.material(s3d.cylinder("shaver_col", 80, 260), *BLUE), x=-360, z=900))
        parts.append(s3d.at(s3d.material(s3d.box("shaver_head", 200, 200, 120), *BLUE), x=-360, z=1160))
        parts.append(s3d.at(s3d.material(s3d.cylinder("shaver_wheel", 180, 24), *STEEL), x=-260, z=1200, ry=90))

    # 6 colorful syrup bottles on right counter
    caps = (RED, GREEN, YELLOW, RED, BLUE, YELLOW)
    with s3d.facets(8):
        for i, cap_mat in enumerate(caps):
            bx = 120 + i * 95
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"syrup_bottle_{i}", 64, 190), *GLASS), x=bx, y=-120, z=864))
            parts.append(s3d.at(s3d.material(s3d.cone(f"syrup_cap_{i}", 32, 48), *cap_mat), x=bx, y=-120, z=1054))

    return s3d.assembly("wf_jp_kakigori_ice_stall", *parts)
