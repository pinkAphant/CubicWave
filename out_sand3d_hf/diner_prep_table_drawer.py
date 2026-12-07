"""Commercial 1.2 m brushed_steel prep workbench with sliding utensil drawer."""
import sand3d as s3d

BRUSHED = ("brushed_steel", "#CCD2DA")
STEEL_DARK = ("steel", "#687078")
RUBBER = ("rubber", "#22252A")

W, D, H = 1200, 740, 920


def build():
    parts = []
    # Four cylindrical steel legs (facets(10)) at z=0 .. 844
    with s3d.facets(10):
        for idx, (lx, ly) in enumerate(((-545, -315), (545, -315), (-545, 315), (545, 315))):
            foot = s3d.at(s3d.material(s3d.cylinder(f"bullet_foot_{idx+1}", 48, 22), *RUBBER), x=lx, y=ly, z=0)
            leg = s3d.at(s3d.material(s3d.cylinder(f"table_leg_{idx+1}", 42, 826), *BRUSHED), x=lx, y=ly, z=18)
            parts.extend([foot, leg])

    # Lower pot-storage shelf at z=220 .. 252
    undershelf = s3d.at(s3d.material(s3d.box("lower_pot_shelf", 1140, 680, 32), *BRUSHED), x=0, y=0, z=220)
    parts.append(undershelf)

    # Rolled-edge brushed_steel worktop at z=840 .. 880 + 40 mm rear upstand (z=880..920)
    worktop = s3d.at(s3d.material(s3d.box("worktop_deck", 1200, 740, 40), *BRUSHED), x=0, y=0, z=840)
    upstand = s3d.at(s3d.material(s3d.box("rear_upstand", 1192, 32, 42), *BRUSHED), x=0, y=354, z=878)
    parts.extend([worktop, upstand])

    # Under-mounted steel drawer housing (open front -Y) at z=686 .. 840
    h_left = s3d.at(s3d.material(s3d.box("drawer_housing_left", 22, 532, 150), *STEEL_DARK), x=-270, y=-40, z=690)
    h_right = s3d.at(s3d.material(s3d.box("drawer_housing_right", 22, 532, 150), *STEEL_DARK), x=270, y=-40, z=690)
    h_back = s3d.at(s3d.material(s3d.box("drawer_housing_back", 518, 22, 150), *STEEL_DARK), x=0, y=219, z=690)
    h_bot = s3d.at(s3d.material(s3d.box("drawer_housing_bottom", 566, 544, 18), *STEEL_DARK), x=0, y=-40, z=686)
    parts.extend([h_left, h_right, h_back, h_bot])

    # Sliding brushed_steel utensil pan with recessed pull on `prep_drawer_slide`
    pan_raw = s3d.at(s3d.material(s3d.box("utensil_drawer_pan", 506, 510, 118), *BRUSHED), x=0, y=-50, z=710)
    pan_cav = s3d.at(s3d.box("drawer_pan_cavity", 466, 470, 96), x=0, y=-50, z=734)
    pan = s3d.cut(pan_raw, pan_cav)
    pull = s3d.at(s3d.material(s3d.box("drawer_recessed_pull", 160, 22, 24), *STEEL_DARK), x=0, y=-312, z=768)
    drawer_group = s3d.group("prep_drawer_group", pan, pull)

    drawer_joint = s3d.joint(
        "prep_drawer_slide",
        drawer_group,
        on=s3d.bbox(h_bot, "-Y"),
        kind="prismatic",
        axis="-Y",
        range=(0, 380),
    )
    parts.append(drawer_joint)

    return s3d.assembly("diner_prep_table_drawer", *parts)
