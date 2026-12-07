"""Full 40ft high-cube dark-green ISO shipping container at z=0 (12192x2438x2896mm)."""
import sand3d as s3d

GREEN = ("painted_metal", "#234F36")
STEEL = ("steel", "#34393F")
BRUSHED = ("brushed_steel", "#BCC4CC")
OAK = ("oak", "#A47647")


def build():
    # Inset shell 4mm from corner castings so ISO castings don't share coplanar outer planes
    outer = s3d.box("container_40_outer", 12180, 2426, 2884)
    inner_cut = s3d.at(s3d.box("container_40_cut", 12040, 2260, 2640), x=120, y=0, z=120)
    shell = s3d.at(s3d.material(s3d.cut(outer, inner_cut), *GREEN), x=0, y=0, z=6)
    deck = s3d.at(s3d.material(s3d.box("oak_interior_deck", 11960, 2250, 36), *OAK), x=-40, y=0, z=100)

    parts = [shell, deck]
    # 8 ISO corner castings spanning exact 12192 x 2438 x 2896
    for sx in [-6006, 6006]:
        for sy in [-1129, 1129]:
            for sz in [0, 2716]:
                parts.append(s3d.at(s3d.material(s3d.box(f"iso_cast_{sx}_{sy}_{sz}", 180, 180, 180), *STEEL), x=sx, y=sy, z=sz))

    # Twin tall hinged rear steel cargo doors at +X with cam locking rods
    door_l = s3d.at(s3d.material(s3d.box("door_left_panel", 40, 1120, 2620), *GREEN), x=6060, y=565, z=125)
    rod_l1 = s3d.at(s3d.material(s3d.box("cam_rod_l1", 24, 24, 2500), *BRUSHED), x=6080, y=220, z=180)
    rod_l2 = s3d.at(s3d.material(s3d.box("cam_rod_l2", 24, 24, 2500), *BRUSHED), x=6080, y=680, z=180)
    door_l_grp = s3d.group("door_left_group", door_l, rod_l1, rod_l2)
    s3d.joint("door_left_hinge", door_l_grp, on=s3d.bbox(shell, "+X+Y-Z"), kind="revolute", axis="Z", range=(0, 250))

    door_r = s3d.at(s3d.material(s3d.box("door_right_panel", 40, 1120, 2620), *GREEN), x=6060, y=-565, z=125)
    rod_r1 = s3d.at(s3d.material(s3d.box("cam_rod_r1", 24, 24, 2500), *BRUSHED), x=6080, y=-220, z=180)
    rod_r2 = s3d.at(s3d.material(s3d.box("cam_rod_r2", 24, 24, 2500), *BRUSHED), x=6080, y=-680, z=180)
    door_r_grp = s3d.group("door_right_group", door_r, rod_r1, rod_r2)
    s3d.joint("door_right_hinge", door_r_grp, on=s3d.bbox(shell, "+X-Y-Z"), kind="revolute", axis="Z", range=(-250, 0))

    return s3d.assembly("container_40ft_green", *parts, door_l_grp, door_r_grp)
