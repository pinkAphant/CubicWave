"""c12_fire_escape_balcony_3x1500: cast-iron wall-mounted fire-escape landing balcony."""
import sand3d as s3d

IRON = ("steel", "#2b3036")
GRATE = ("steel", "#383e45")


def build():
    frame = [
        s3d.material(s3d.at(s3d.box("frame_front", 3000, 60, 60), y=720, z=350), *IRON),
        s3d.material(s3d.at(s3d.box("frame_back", 3000, 60, 60), y=-720, z=350), *IRON),
        s3d.material(s3d.at(s3d.box("frame_left", 60, 1370, 60), x=-1465, z=350), *IRON),
        s3d.material(s3d.at(s3d.box("frame_right", 60, 1370, 60), x=1465, z=350), *IRON),
        s3d.material(s3d.at(s3d.box("cutout_stringer", 60, 1370, 60), x=750, z=342), *IRON),
    ]

    bars = []
    x = -1445
    i = 0
    while x <= 715:
        bars.append(s3d.material(
            s3d.at(s3d.box(f"walkway_bar_{i}", 50, 1400, 40), x=x, z=366), *GRATE))
        x += 120
        i += 1
    for j, bx in enumerate((835, 955, 1075, 1195, 1315, 1435)):
        bars.append(s3d.material(
            s3d.at(s3d.box(f"walkway_bar_stub_f{j}", 50, 100, 40), x=bx, y=650, z=366), *GRATE))
        bars.append(s3d.material(
            s3d.at(s3d.box(f"walkway_bar_stub_b{j}", 50, 100, 40), x=bx, y=-650, z=366), *GRATE))

    brackets = []
    for i, bx in enumerate((-1195, 8, 1208)):
        brackets.append(s3d.material(
            s3d.at(s3d.box(f"wall_plate_{i}", 120, 40, 350), x=bx, y=-730, z=0), *IRON))
        brackets.append(s3d.material(
            s3d.at(s3d.box(f"diag_strut_{i}", 60, 1498, 60), x=bx, y=-7, z=176, rx=12.9), *IRON))

    railing = [
        s3d.material(s3d.at(s3d.box("rail_top_front", 3000, 50, 50), y=720, z=1400), *IRON),
        s3d.material(s3d.at(s3d.box("rail_top_left", 50, 1370, 50), x=-1465, z=1400), *IRON),
        s3d.material(s3d.at(s3d.box("rail_top_right_f", 50, 90, 50), x=1465, y=645, z=1400), *IRON),
        s3d.material(s3d.at(s3d.box("rail_top_right_b", 50, 90, 50), x=1465, y=-645, z=1400), *IRON),
        s3d.material(s3d.at(s3d.box("rail_mid_front", 3000, 38, 30), y=720, z=900), *IRON),
    ]
    n = 0
    for px in range(-1350, 1351, 300):
        railing.append(s3d.material(
            s3d.at(s3d.box(f"picket_{n}", 30, 30, 1000), x=px, y=720, z=405), *IRON))
        n += 1
    for py in range(-600, 601, 300):
        railing.append(s3d.material(
            s3d.at(s3d.box(f"picket_{n}", 30, 30, 1000), x=-1465, y=py, z=405), *IRON))
        n += 1
    for py in (-645, 645):
        railing.append(s3d.material(
            s3d.at(s3d.box(f"picket_{n}", 30, 30, 1000), x=1465, y=py, z=405), *IRON))
        n += 1

    return s3d.assembly(
        "c12_fire_escape_balcony_3x1500", *frame, *bars, *brackets, *railing)
