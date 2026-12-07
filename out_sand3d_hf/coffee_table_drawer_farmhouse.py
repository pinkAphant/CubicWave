"""coffee_table_drawer_farmhouse — 1240x660x460 mm pine farmhouse coffee table
with lower shelf, two real drawer cavities, sliding drawers, walnut plank top."""
import sand3d as s3d

W, D, H = 1240, 660, 460
PINE = ("pine", "#C49A64")
WALNUT = ("walnut", "#644127")
STEEL = ("steel", "#35393E")


def build():
    parts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            leg = s3d.at(s3d.box(f"chunky_leg_{sx}_{sy}", 70, 70, 420),
                         x=sx * 585, y=sy * 295, z=0)
            parts.append(s3d.material(leg, *PINE))

    shelf = s3d.at(s3d.box("lower_shelf", 1100, 540, 24), z=120)
    parts.append(s3d.material(shelf, *PINE))

    apron = s3d.at(s3d.box("apron_box", 1150, 570, 164), z=250)
    for i, sx in enumerate((-1, 1)):
        apron = s3d.cut(apron, s3d.at(
            s3d.box(f"drawer_cavity_{i}", 510, 520, 140),
            x=sx * 275, y=-10, z=265))
    parts.append(s3d.material(apron, *PINE))

    top = s3d.at(s3d.box("walnut_plank_top", W, D, 40), z=420)
    parts.append(s3d.material(top, *WALNUT))

    for i, tag in enumerate(("l", "r")):
        sx = -1 if i == 0 else 1
        z0 = 265
        bin_ = s3d.at(s3d.box(f"drawer_bin_{tag}", 490, 500, 118),
                      x=sx * 275, y=-10, z=z0 + 11)
        face = s3d.at(s3d.box(f"drawer_face_{tag}", 520, 24, 134),
                      x=sx * 275, y=-285, z=z0)
        with s3d.facets(8):
            pull = s3d.at(s3d.torus(f"cup_pull_{tag}", 70, 12),
                          x=sx * 275, y=-265, z=z0 + 67, rx=90)
        drawer = s3d.group(f"drawer_{tag}_link", s3d.material(bin_, *PINE),
                           s3d.material(face, *PINE),
                           s3d.material(pull, *STEEL))
        s3d.joint(f"drawer_{tag}", drawer, on=s3d.bbox(apron, "-Y"),
                  kind="prismatic", axis="-Y", range=(0, 320))
        parts.append(drawer)
    return s3d.assembly("coffee_table_drawer_farmhouse", *parts)
