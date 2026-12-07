"""prop_workbench_tier2: 1500 x 700 x 1100 steel workbench, 65 kg.

Four 90 x 90 legs (z 0..780) at y 110 / 590; top slab 1500 x 700 x 60
(z 780..840, y 0..700); pegboard 1500 x 28 x 260 at the back (y 672..700,
z 840..1100) with a 6 x 3 grid of d24 holes cut; bottom shelf 1320 x 620 x 30
(z 60..90); side stretchers; bench vise on the top front-left (base + jaws +
screw, z 840..960). ONE static `body`; chamfers per piece at creation.
"""
import sand3d as s3d

W, D, H = 1500, 700, 1100

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 65.0},
    "root_extras": {
        "propRole": "workbench_tier2",
        "socketType": "floor",
        "contactDots": [],
    },
}


def build():
    body = s3d.chamfer(s3d.at(s3d.box("body", 1500, 700, 60), y=350, z=780),
                       8, "top")      # join keeps this name
    for sx in (-1, 1):
        for sy in (110, 590):
            leg = s3d.chamfer(s3d.at(s3d.box("leg", 90, 90, 780),
                                     x=660 * sx, y=sy, z=0), 5, "side")
            body = s3d.join(body, leg)
    for sx in (-1, 1):
        stretcher = s3d.at(s3d.box("stretcher", 70, 480, 70),
                           x=660 * sx, y=350, z=690)
        body = s3d.join(body, stretcher)
    shelf = s3d.chamfer(s3d.at(s3d.box("bottom_shelf", 1320, 620, 30),
                               y=350, z=60), 3, "side")
    body = s3d.join(body, shelf)
    board = s3d.chamfer(s3d.at(s3d.box("pegboard", 1500, 28, 260),
                               y=686, z=840), 5, "top")
    body = s3d.join(body, board)
    holes = [s3d.at(s3d.cylinder(f"peg_hole_{i}_{j}", 24, 80),
                    x=-500 + 200 * i, y=686, z=880 + 85 * j)
             for i in range(6) for j in range(3)]
    body = s3d.cut(body, *holes)
    # bench vise, front-left on the top
    vise = s3d.at(s3d.box("vise_base", 240, 130, 60), x=-440, y=145, z=840)
    jaw_fixed = s3d.at(s3d.box("vise_jaw_fixed", 240, 40, 120), x=-440, y=190, z=840)
    jaw_move = s3d.at(s3d.box("vise_jaw_move", 240, 40, 120), x=-440, y=100, z=840)
    screw = s3d.at(s3d.cylinder("vise_screw", 26, 260),
                   x=-440, y=300, z=884, rx=90)  # along -Y, through both jaws
    body = s3d.join(body, vise, jaw_fixed, jaw_move, screw)
    return s3d.assembly("prop_workbench_tier2", body)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_workbench_tier2.glb")
