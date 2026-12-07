"""Pentagonal corner bedroom wardrobe with angled 45-deg front door."""
import sand3d as s3d

OAK = ("oak", "#A57848")
CHROME = ("chrome", "#D4DCE0")
STEEL = ("brushed_steel", "#A4ACB2")

SIZE = 900
HEIGHT = 2000


def build():
    parts = []
    # Pentagonal oak carcass: back walls along +X (+450) and +Y (+450), angled front facing -X/-Y
    outer_prof = s3d.poly([
        (-450, 450),
        (450, 450),
        (450, -450),
        (0, -450),
        (-450, 0),
    ])
    inner_prof = s3d.poly([
        (-420, 420),
        (420, 420),
        (420, -420),
        (10, -420),
        (-420, 10),
    ])
    carc_outer = s3d.at(s3d.material(s3d.extrude("corner_wardrobe_body", outer_prof, HEIGHT), *OAK), z=0)
    carc_cav = s3d.at(s3d.extrude("corner_wardrobe_cavity", inner_prof, HEIGHT - 100), z=70)
    carcass = s3d.cut(carc_outer, carc_cav)
    parts.append(carcass)

    # Upper triangular hat shelf at z=1640 (embeds 4 mm into back walls) + angled chrome closet rod at z=1560
    shelf_prof = s3d.poly([(-424, 424), (424, 424), (424, -424)])
    hat_shelf = s3d.at(s3d.material(s3d.extrude("wardrobe_hat_shelf", shelf_prof, 24), *OAK), z=1640)
    parts.append(hat_shelf)

    with s3d.facets(8):
        rod = s3d.at(
            s3d.material(s3d.cylinder("wardrobe_closet_rod", 24, 560), *CHROME),
            x=-198,
            y=198,
            z=1560,
            ry=90,
            rz=-45,
        )
        parts.append(rod)

    # Twin vertical brackets suspending closet rod from hat_shelf underside
    for bx, by in [(-140, 140), (140, -140)]:
        bracket = s3d.at(
            s3d.material(s3d.box(f"wardrobe_rod_bracket_{bx}", 16, 16, 84), *CHROME),
            x=bx,
            y=by,
            z=1560,
        )
        parts.append(bracket)

    # Single paneled door (580 x 24 x 1860) on the 45-deg front opening via door_corner
    door_panel = s3d.at(
        s3d.material(s3d.box("wardrobe_corner_door", 580, 24, 1860), *OAK),
        x=-215,
        y=-215,
        z=70,
        rz=45,
    )
    door_handle = s3d.at(
        s3d.material(s3d.box("wardrobe_door_handle", 18, 22, 160), *STEEL),
        x=-340,
        y=-120,
        z=950,
        rz=45,
    )
    door_grp = s3d.group("wardrobe_door_group", door_panel, door_handle)
    door_joint = s3d.joint(
        "door_corner",
        door_grp,
        on=s3d.bbox(carcass, "-X"),
        kind="revolute",
        axis="-Z",
        range=(0, 100),
    )
    parts.append(door_joint)

    return s3d.assembly("wardrobe_corner_single", *parts)
