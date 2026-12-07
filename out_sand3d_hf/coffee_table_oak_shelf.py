"""coffee_table_oak_shelf — 1200x620x440 mm solid oak coffee table with open
lower magazine shelf, chamfered legs and top, floor z=0."""
import sand3d as s3d

W, D, H = 1200, 620, 440
OAK = ("oak", "#A67948")


def build():
    parts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            leg = s3d.at(s3d.chamfer(
                s3d.box(f"chamfered_leg_{sx}_{sy}", 56, 56, 400), 6),
                x=sx * 572, y=sy * 282, z=0)
            parts.append(s3d.material(leg, *OAK))

    for sx in (-1, 1):
        apron = s3d.at(s3d.box(f"side_apron_{sx}", 32, 520, 58),
                       x=sx * 552, z=336)
        parts.append(s3d.material(apron, *OAK))

    shelf = s3d.at(s3d.box("magazine_shelf", 1170, 590, 24), z=140)
    parts.append(s3d.material(shelf, *OAK))

    top = s3d.at(s3d.chamfer(s3d.box("oak_tabletop", W, D, 40), 8), z=400)
    parts.append(s3d.material(top, *OAK))
    return s3d.assembly("coffee_table_oak_shelf", *parts)
