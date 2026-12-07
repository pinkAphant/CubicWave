"""Warehouse shipping and packing workbench station with dispensers."""
import sand3d as s3d

BLUE = ("painted_metal", "#28527A")
BIRCH = ("birch", "#D4B282")
CARTON = ("pine", "#B88E5A")
DARK = ("painted_metal", "#22252A")
ORANGE = ("plastic", "#E25C24")
FOAM = ("foam", "#DCE4EA")

W = 1820
D = 840
H = 1860


def build():
    parts = []

    for sx in (-1, 1):
        for sy in (-1, 1):
            leg = s3d.at(
                s3d.material(s3d.box(f"frame_leg_{sx}_{sy}", 50, 50, 842), *BLUE),
                x=sx * (W // 2 - 25),
                y=sy * (D // 2 - 25),
                z=0,
            )
            parts.append(leg)

    lower_shelf = s3d.at(
        s3d.material(s3d.box("lower_shelf", W - 40, D - 40, 26), *BLUE),
        x=0,
        y=0,
        z=140,
    )
    parts.append(lower_shelf)

    for i, dx in enumerate((-620, -280, 60, 400)):
        divider = s3d.at(
            s3d.material(s3d.box(f"carton_divider_{i}", 18, D - 80, 520), *BLUE),
            x=dx,
            y=0,
            z=164,
        )
        parts.append(divider)

    for i, (bx, bw, bh) in enumerate(((-450, 38, 480), (-110, 38, 440), (230, 38, 500))):
        flat_box = s3d.at(
            s3d.material(s3d.box(f"flat_carton_{i}", bw, D - 120, bh), *CARTON),
            x=bx,
            y=0,
            z=164,
        )
        parts.append(flat_box)

    tabletop = s3d.at(
        s3d.material(s3d.box("birch_tabletop", W, D, 40), *BIRCH),
        x=0,
        y=0,
        z=840,
    )
    parts.append(tabletop)

    printer = s3d.at(
        s3d.material(s3d.box("label_printer", 210, 240, 165), *DARK),
        x=-580,
        y=-80,
        z=878,
    )
    tape_gun = s3d.at(
        s3d.material(s3d.box("tape_gun", 180, 68, 120), *ORANGE),
        x=320,
        y=-180,
        z=878,
    )
    parts.extend([printer, tape_gun])

    for sx in (-1, 1):
        upright = s3d.at(
            s3d.material(s3d.box(f"rear_upright_{sx}", 50, 50, H - 878), *BLUE),
            x=sx * (W // 2 - 25),
            y=D // 2 - 25,
            z=878,
        )
        arm = s3d.at(
            s3d.material(s3d.box(f"dispenser_bracket_{sx}", 30, 120, 40), *BLUE),
            x=sx * (W // 2 - 25),
            y=D // 2 - 75,
            z=1240,
        )
        parts.extend([upright, arm])

    top_shelf = s3d.at(
        s3d.material(s3d.box("overhead_shelf", W - 40, 380, 28), *BLUE),
        x=0,
        y=D // 2 - 190,
        z=1540,
    )
    parts.append(top_shelf)

    for i, (cx, cw, cd, ch) in enumerate(
        ((-520, 340, 300, 280), (-120, 380, 310, 290), (340, 420, 300, 260))
    ):
        box = s3d.at(
            s3d.material(s3d.box(f"overhead_carton_{i}", cw, cd, ch), *CARTON),
            x=cx,
            y=D // 2 - 190,
            z=1566,
        )
        parts.append(box)

    with s3d.facets(10):
        dispenser_bar = s3d.at(
            s3d.material(s3d.cylinder("dispenser_bar", 26, W - 40), *DARK),
            x=-(W - 40) // 2,
            y=D // 2 - 115,
            z=1260,
            ry=90,
        )
        kraft_roll = s3d.at(
            s3d.material(s3d.cylinder("kraft_paper_roll", 190, 760), *CARTON),
            x=-820,
            y=D // 2 - 115,
            z=1260,
            ry=90,
        )
        bubble_roll = s3d.at(
            s3d.material(s3d.cylinder("bubble_wrap_roll", 220, 760), *FOAM),
            x=60,
            y=D // 2 - 115,
            z=1260,
            ry=90,
        )
        parts.extend([dispenser_bar, kraft_roll, bubble_roll])

    return s3d.assembly("ind_packing_workbench", *parts)
