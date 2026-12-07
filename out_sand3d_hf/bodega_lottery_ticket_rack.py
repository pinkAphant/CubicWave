"""Countertop scratch-off lottery ticket dispenser rack with illuminated marquee."""
import sand3d as s3d

BLACK = ("plastic", "#24262A")
GLASS = ("glass", "#DDEEF2")
MARQUEE = ("light", "#FFD84D")
TICKET_MATS = [
    ("glossy_plastic", "#F2C94C"),
    ("glossy_plastic", "#EB5757"),
    ("glossy_plastic", "#27AE60"),
    ("glossy_plastic", "#2D9CDB"),
]

WIDTH = 620
DEPTH = 340
HEIGHT = 460


def build():
    parts = []
    # Black plastic stepped plinth at z=0..30
    plinth = s3d.at(
        s3d.material(s3d.box("ticket_rack_plinth", WIDTH, DEPTH, 30), *BLACK),
        z=0,
    )
    parts.append(plinth)

    # 3-row x 4-column dispenser cubby grid built from 10 mm clear glass dividers (z=30..380)
    # 5 vertical dividers (inset in Y and starting at z=40 to avoid coplanar overlap) + 4 horizontal shelves
    for v_idx in range(5):
        vx = -305 + v_idx * 152
        v_div = s3d.at(
            s3d.material(s3d.box(f"ticket_div_vert_{v_idx + 1}", 10, DEPTH - 28, 340), *GLASS),
            x=vx,
            y=10,
            z=40,
        )
        parts.append(v_div)

    for h_idx in range(4):
        hz = 30 + h_idx * 113
        h_shelf = s3d.at(
            s3d.material(s3d.box(f"ticket_shelf_horiz_{h_idx + 1}", WIDTH - 20, DEPTH - 20, 10), *GLASS),
            y=10,
            z=hz,
        )
        parts.append(h_shelf)

    # 12 colored glossy_plastic ticket stacks inside the 3x4 cubbies
    for r_idx in range(3):
        rz = 40 + r_idx * 113
        for c_idx in range(4):
            cx = -229 + c_idx * 152
            mat = TICKET_MATS[(r_idx + c_idx) % len(TICKET_MATS)]
            stack = s3d.at(
                s3d.material(s3d.box(f"ticket_stack_{r_idx}_{c_idx}", 112, 240, 68), *mat),
                x=cx,
                y=10,
                z=rz,
            )
            parts.append(stack)

    # Glowing yellow header marquee box at z=380..460
    marquee_box = s3d.at(
        s3d.material(s3d.box("ticket_marquee_housing", WIDTH, 110, 80), *BLACK),
        y=105,
        z=380,
    )
    marquee_face = s3d.at(
        s3d.material(s3d.box("ticket_marquee_light", WIDTH - 24, 16, 56), *MARQUEE),
        y=46,
        z=392,
    )
    parts.extend([marquee_box, marquee_face])

    return s3d.assembly("bodega_lottery_ticket_rack", *parts)
