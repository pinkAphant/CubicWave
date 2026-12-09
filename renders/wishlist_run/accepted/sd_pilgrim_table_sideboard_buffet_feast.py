"""Autumn harvest walnut buffet sideboard with sliding drawers and chafing dishes."""
import sand3d as s3d

WALNUT = ("walnut", "#52331E")
BRASS = ("brass", "#C99A3B")
COPPER = ("copper", "#C46D3B")

W, D, H = 1650, 520, 920


def build():
    parts = []
    # Four walnut legs (z=0..220)
    for idx, (lx, ly) in enumerate(((-760, -200), (760, -200), (-760, 200), (760, 200))):
        leg = s3d.at(s3d.box("credenza_leg_%d" % idx, 64, 64, 220), x=lx, y=ly, z=0)
        parts.append(s3d.material(leg, *WALNUT))

    # Lower shelf & upper credenza carcass (z=220..740)
    lower_shelf = s3d.at(s3d.box("credenza_lower_shelf", 1580, 480, 32), z=220)
    top_slab = s3d.at(s3d.chamfer(s3d.box("credenza_top_slab", W, D, 44), 6), z=696)
    back_panel = s3d.at(s3d.box("credenza_back_panel", 1580, 28, 444), y=246, z=252)
    side_l = s3d.at(s3d.box("credenza_side_l", 32, 480, 444), x=-794, z=252)
    side_r = s3d.at(s3d.box("credenza_side_r", 32, 480, 444), x=794, z=252)
    mid_divider = s3d.at(s3d.box("credenza_mid_divider", 28, 452, 444), z=252)
    parts.extend([
        s3d.material(lower_shelf, *WALNUT),
        s3d.material(top_slab, *WALNUT),
        s3d.material(back_panel, *WALNUT),
        s3d.material(side_l, *WALNUT),
        s3d.material(side_r, *WALNUT),
        s3d.material(mid_divider, *WALNUT),
    ])

    # Two sliding walnut drawers with brass pulls
    for side, dx, jname in (("l", -400, "buffet_drawer_l"), ("r", 400, "buffet_drawer_r")):
        d_box = s3d.at(s3d.box("buffet_drawer_%s_box" % side, 720, 420, 220), x=dx, y=-10, z=260)
        d_face = s3d.at(s3d.box("buffet_drawer_%s_face" % side, 740, 24, 240), x=dx, y=-236, z=250)
        d_pull = s3d.at(s3d.box("buffet_drawer_%s_pull" % side, 140, 20, 24), x=dx, y=-250, z=358)
        grp = s3d.group(
            "buffet_drawer_%s_group" % side,
            s3d.material(d_box, *WALNUT),
            s3d.material(d_face, *WALNUT),
            s3d.material(d_pull, *BRASS),
        )
        parts.append(s3d.joint(jname, grp, on=s3d.bbox(side_l, "-Y-Z"), kind="prismatic", axis="-Y", range=(0, 320)))

    # Three copper warming chafing dishes on top (z=740..920)
    with s3d.facets(12):
        for idx, cx in enumerate((-480, 0, 480)):
            stand = s3d.at(s3d.cylinder("chafing_stand_%d" % idx, 260, 40), x=cx, y=0, z=740)
            pot = s3d.at(s3d.cylinder("chafing_pot_%d" % idx, 280, 90), x=cx, y=0, z=780)
            lid = s3d.at(s3d.cone("chafing_lid_%d" % idx, 290, 50, d2=60), x=cx, y=0, z=870)
            parts.extend([
                s3d.material(stand, *BRASS),
                s3d.material(pot, *COPPER),
                s3d.material(lid, *COPPER),
            ])

    return s3d.assembly("sd_pilgrim_table_sideboard_buffet_feast", *parts)
