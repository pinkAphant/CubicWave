"""C12 3000x3000x2500 mm street wallride quarter-bank."""
import math
import sand3d as s3d

CONCRETE = ("concrete", "#D4D0C5")
PINE = ("pine", "#B68A57")
STEEL = ("steel", "#3A4048")


def build():
    base_slab = s3d.at(
        s3d.material(s3d.box("wallride_floor_slab", 3000, 3000, 200), *CONCRETE),
        x=0,
        y=0,
        z=0,
    )

    # Tight 900 mm radius concrete transition curving into 78-deg wallride
    # For ry=90, poly points are (-Z_local, Y)
    trans_pts = [(0, -200)]
    r = 900
    cy = -200
    cz = 900
    for i in range(1, 9):
        ang = math.radians(78) * (i / 8.0)
        py = cy + round(r * math.sin(ang))
        pz = cz - round(r * math.cos(ang))
        trans_pts.append((-pz, py))
    trans_pts.extend([(-2270, 1120), (-2270, 1496), (0, 1496)])

    transition = s3d.at(
        s3d.material(s3d.extrude("wallride_concrete_bank", s3d.poly(trans_pts), 2992), *CONCRETE),
        x=-1496,
        y=0,
        z=200,
        ry=90,
    )

    # Planked pine wallride panel on the steep 78-deg face
    wall_panel = s3d.at(
        s3d.material(s3d.box("pine_wallride_panel", 2920, 160, 1680), *PINE),
        x=0,
        y=1060,
        z=810,
        rx=-12,
    )

    # Top steel pipe lip at z=2500
    with s3d.facets(10):
        top_lip = s3d.at(
            s3d.material(s3d.cylinder("top_steel_pipe_lip", 60, 2984), *STEEL),
            x=-1492,
            y=1120,
            z=2470,
            ry=90,
        )

    return s3d.assembly(
        "c12_skate_wallride_bank_3x3",
        base_slab,
        transition,
        wall_panel,
        top_lip,
    )
