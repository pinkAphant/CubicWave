"""bar_pool_table - 2540x1420x810 mm regulation tavern billiard table with racked balls."""
import sand3d as s3d

W, D, H = 2540, 1420, 810
WALNUT = ("walnut", "#563520")
BRASS = ("brass", "#D4A446")
FELT = ("velvet", "#1E6B42")
CUSHION = ("velvet", "#1A5A38")
BLACK = ("painted_metal", "#1E2024")
WHITE = ("glossy_plastic", "#F4F2EA")

BALL_COLORS = ["#D8B024", "#B8302A", "#2255A4", "#7A2A8C", "#E07020",
               "#2A7A3A", "#8C2A2A", "#20242A", "#D8B024", "#B8302A"]


def _b(name, w, d, h, mat, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat),
                  x=x, y=y, z=z, rx=rx, ry=ry, rz=rz)


def build():
    p = []
    with s3d.facets(12):
        # four chunky turned pedestal legs
        for sx, tx in ((-1, "l"), (1, "r")):
            for sy, ty in ((-1, "f"), (1, "b")):
                x, y = sx * (W / 2 - 210), sy * (D / 2 - 180)
                p.append(s3d.at(s3d.material(
                    s3d.cylinder(f"leg_{tx}{ty}_base", 220, 90), *WALNUT), x=x, y=y, z=0))
                p.append(s3d.at(s3d.material(
                    s3d.cylinder(f"leg_{tx}{ty}_shaft", 130, 260), *WALNUT), x=x, y=y, z=90))
                p.append(s3d.at(s3d.material(
                    s3d.cylinder(f"leg_{tx}{ty}_collar", 190, 80), *WALNUT), x=x, y=y, z=350))
    # deep apron frame
    p.append(_b("apron_front", W - 420, 110, 180, WALNUT, y=-(D / 2 - 135), z=430))
    p.append(_b("apron_back", W - 420, 110, 180, WALNUT, y=(D / 2 - 135), z=430))
    p.append(_b("apron_left", 110, D - 380, 180, WALNUT, x=-(W / 2 - 135), z=430))
    p.append(_b("apron_right", 110, D - 380, 180, WALNUT, x=(W / 2 - 135), z=430))
    # brass coin-slot bezel on apron front + ball return trough
    p.append(_b("coin_bezel", 120, 20, 60, BRASS, x=-W / 4, y=-(D / 2 - 78), z=500))
    p.append(_b("ball_return_trough", 500, 70, 90, WALNUT, x=W / 4, y=-(D / 2 - 90), z=440))
    p.append(_b("ball_return_mouth", 140, 24, 70, BLACK, x=W / 4, y=-(D / 2 - 55), z=455))

    # slate bed + felt with 6 real cut drop pockets
    bed = _b("slate_bed", W - 200, D - 200, 70, ("concrete", "#3A3E44"), z=610)
    pockets = [(-(W / 2 - 200), -(D / 2 - 200)), (W / 2 - 200, -(D / 2 - 200)),
               (-(W / 2 - 200), D / 2 - 200), (W / 2 - 200, D / 2 - 200),
               (0, -(D / 2 - 200)), (0, D / 2 - 200)]
    with s3d.facets(10):
        p.append(s3d.cut(bed, *[
            s3d.at(s3d.cylinder(f"pocket_bed_cut_{i}", 150, 140), x=px, y=py, z=600)
            for i, (px, py) in enumerate(pockets)]))
    felt = _b("felt_bed", W - 220, D - 220, 20, FELT, z=684)
    with s3d.facets(10):
        p.append(s3d.cut(felt, *[
            s3d.at(s3d.cylinder(f"pocket_felt_cut_{i}", 150, 140), x=px, y=py, z=670)
            for i, (px, py) in enumerate(pockets)]))

    # beveled cushioned rails + brass corner castings
    # rails span full table extents
    rails = [
        ("rail_front", W, 170, 130, 0, -(D / 2 - 85)),
        ("rail_back", W, 170, 130, 0, (D / 2 - 85)),
        ("rail_left", 170, D - 440, 130, -(W / 2 - 85), 0),
        ("rail_right", 170, D - 440, 130, (W / 2 - 85), 0),
    ]
    for name, w, d, h, x, y in rails:
        rail = _b(name, w, d, h, WALNUT, x=x, y=y, z=680)
        s3d.chamfer(rail, 20, edges="all")
        p.append(rail)
    cushions = [
        ("cush_f", W - 460, 60, 70, 0, -(D / 2 - 200)),
        ("cush_b", W - 460, 60, 70, 0, (D / 2 - 200)),
        ("cush_l", 60, D - 460, 70, -(W / 2 - 200), 0),
        ("cush_r", 60, D - 460, 70, (W / 2 - 200), 0),
    ]
    for name, w, d, h, x, y in cushions:
        p.append(_b(name, w, d, h, CUSHION, x=x, y=y, z=690))
    for i, (px, py) in enumerate(pockets[:4]):
        p.append(_b(f"corner_casting_{i}", 190, 190, 32, BRASS, x=px, y=py, z=772))

    # racked triangle of 15 balls + cue ball
    with s3d.facets(6):
        r = 29
        row_y = -D / 2 + 420
        n = 0
        for row in range(5):
            for k in range(row + 1):
                x = (k - row / 2) * (2 * r + 2)
                y = row_y + row * (2 * r + 2) * 0.88
                col = BALL_COLORS[n % len(BALL_COLORS)]
                p.append(s3d.at(s3d.material(
                    s3d.cylinder(f"ball_{n}", 58, 58), "glossy_plastic", col),
                    x=x, y=y, z=704))
                n += 1
        p.append(s3d.at(s3d.material(s3d.cylinder("cue_ball", 58, 58), *WHITE),
                        x=0, y=-D / 2 + 300, z=704))
    # walnut triangle rack (tubular) around the racked balls
    rack = s3d.wire("triangle_rack", [
        (-200, -D / 2 + 300, 706), (200, -D / 2 + 300, 706),
        (0, -D / 2 + 646, 706), (-200, -D / 2 + 300, 706)], 24)
    p.append(s3d.material(rack, *WALNUT))
    return s3d.assembly("bar_pool_table", *p)
