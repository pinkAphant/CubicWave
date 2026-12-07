"""Open-air pre-arranged interior shelf mug cluster (400x240x104mm)."""
import sand3d as s3d

LINER = ("plastic", "#D8D4CA")

MUG_SPECS = [
    ("crimson", ("ceramic", "#C93D33"), -140, -56, 25),
    ("mustard", ("ceramic", "#E5B342"), 0, -56, 135),
    ("teal", ("ceramic", "#3B8686"), 140, -56, -40),
    ("cream", ("ceramic", "#F3EFE5"), -140, 56, -140),
    ("cobalt", ("ceramic", "#2D5D91"), 0, 56, 65),
    ("terracotta", ("ceramic", "#CD6F4B"), 140, 56, 175),
]


def make_mug(name, mat, mx, my, rot_z):
    body_outer = s3d.cylinder(f"mug_body_{name}", 90, 100)
    body_cut = s3d.at(s3d.cylinder(f"mug_cut_{name}", 68, 90), x=0, y=0, z=12)
    cup = s3d.material(s3d.cut(body_outer, body_cut), *mat)

    # D-handle with offset thicknesses so no coplanar outer faces
    top_bar = s3d.at(s3d.box(f"mug_h_top_{name}", 22, 10, 12), x=48, y=0, z=70)
    bot_bar = s3d.at(s3d.box(f"mug_h_bot_{name}", 22, 10, 12), x=48, y=0, z=22)
    vert_bar = s3d.at(s3d.box(f"mug_h_vert_{name}", 14, 14, 66), x=58, y=0, z=19)
    grp = s3d.group(
        f"mug_{name}",
        cup,
        s3d.material(top_bar, *mat),
        s3d.material(bot_bar, *mat),
        s3d.material(vert_bar, *mat),
    )
    return s3d.at(grp, x=mx, y=my, z=4, rz=rot_z)


def build():
    liner = s3d.at(
        s3d.material(s3d.box("shelf_liner_mat", 400, 240, 10), *LINER),
        x=0,
        y=0,
        z=0,
    )
    mugs = [liner]
    with s3d.facets(10):
        for name, mat, mx, my, rz in MUG_SPECS:
            mugs.append(make_mug(name, mat, mx, my, rz))
    return s3d.assembly("kit_dish_insert_mugs_cluster", *mugs)
