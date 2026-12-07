"""Twin-column birch and steel office staff coat locker seated at z=0."""
import sand3d as s3d

SLATE = ("painted_metal", "#464E58")
BIRCH = ("birch", "#D4B484")
CHROME = ("chrome", "#D0D6DC")
STEEL = ("brushed_steel", "#B8BEC6")


def build():
    # 80 mm toe-kick
    kick = s3d.at(
        s3d.material(s3d.box("locker_toe_kick", 860, 420, 80), *SLATE),
        y=20,
        z=0,
    )

    # Matte slate cabinet carcass (900 x 452 x 1780 at z=80..1860), hollowed into 2 compartments
    outer = s3d.at(
        s3d.material(s3d.box("locker_carcass", 900, 452, 1780), *SLATE),
        y=14,
        z=80,
    )
    cav_l = s3d.at(s3d.box("locker_cav_l", 390, 400, 1690), x=-218, y=-18, z=120)
    cav_r = s3d.at(s3d.box("locker_cav_r", 390, 400, 1690), x=218, y=-18, z=120)
    carcass = s3d.cut(outer, cav_l, cav_r)

    parts = [kick, carcass]

    # Interior hat shelves and chrome hanger rods
    for sx in (-1, 1):
        shelf = s3d.at(
            s3d.material(s3d.box(f"hat_shelf_{sx}", 390, 380, 18), *SLATE),
            x=sx * 218,
            y=10,
            z=1520,
        )
        rod = s3d.at(
            s3d.material(s3d.box(f"hanger_rod_{sx}", 390, 18, 18), *CHROME),
            x=sx * 218,
            y=10,
            z=1440,
        )
        parts.extend([shelf, rod])

    # Twin flush birch doors with brushed_steel pull handles
    door_l_panel = s3d.at(
        s3d.material(s3d.box("coat_door_l_panel", 436, 20, 1740), *BIRCH),
        x=-222,
        y=-220,
        z=100,
    )
    door_l_pull = s3d.at(
        s3d.material(s3d.box("coat_door_l_pull", 18, 22, 160), *STEEL),
        x=-36,
        y=-229,
        z=940,
    )
    door_l_grp = s3d.group("coat_door_l_group", door_l_panel, door_l_pull)
    hinge_l = s3d.joint(
        "coat_door_l",
        door_l_grp,
        on=s3d.bbox(carcass, "-X-Y-Z"),
        kind="revolute",
        axis="-Z",
        range=(0, 105),
    )

    door_r_panel = s3d.at(
        s3d.material(s3d.box("coat_door_r_panel", 436, 20, 1740), *BIRCH),
        x=222,
        y=-220,
        z=100,
    )
    door_r_pull = s3d.at(
        s3d.material(s3d.box("coat_door_r_pull", 18, 22, 160), *STEEL),
        x=36,
        y=-229,
        z=940,
    )
    door_r_grp = s3d.group("coat_door_r_group", door_r_panel, door_r_pull)
    hinge_r = s3d.joint(
        "coat_door_r",
        door_r_grp,
        on=s3d.bbox(carcass, "+X-Y-Z"),
        kind="revolute",
        axis="Z",
        range=(0, 105),
    )

    return s3d.assembly("office_coat_locker_bank", *parts, hinge_l, hinge_r)
