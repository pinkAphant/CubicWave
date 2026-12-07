"""Stepped corporate lobby walnut and marble reception desk."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3A24")
STEEL = ("brushed_steel", "#C4CCD2")
MARBLE = ("marble", "#EEEAE0")
DARK = ("steel", "#2A2E33")


def build():
    parts = []

    # Walnut front apron facade + side returns
    facade = s3d.at(
        s3d.material(s3d.box("walnut_front_apron", 2200, 80, 1080), *WALNUT),
        x=0,
        y=-380,
        z=0,
    )
    left_return = s3d.at(
        s3d.material(s3d.box("walnut_return_left", 80, 790, 1076), *WALNUT),
        x=-1056,
        y=55,
        z=0,
    )
    right_return = s3d.at(
        s3d.material(s3d.box("walnut_return_right", 80, 790, 1076), *WALNUT),
        x=1056,
        y=55,
        z=0,
    )
    parts.extend([facade, left_return, right_return])

    # Horizontal brushed-steel reveal strips on front facade
    for idx, sz in enumerate((260, 540, 820)):
        strip = s3d.at(
            s3d.material(s3d.box(f"steel_reveal_strip_{idx}", 2160, 12, 18), *STEEL),
            x=0,
            y=-422,
            z=sz,
        )
        parts.append(strip)

    # Raised white marble visitor sign-in gallery ledge (z=1080..1140)
    marble_ledge = s3d.at(
        s3d.material(s3d.box("marble_visitor_ledge", 2200, 340, 60), *MARBLE),
        x=0,
        y=-280,
        z=1080,
    )
    # Lower open-knee clerk workdesk at z=700..740
    workdesk = s3d.at(
        s3d.material(s3d.box("clerk_workdesk_top", 2040, 740, 40), *WALNUT),
        x=0,
        y=30,
        z=700,
    )
    parts.extend([marble_ledge, workdesk])

    # Right-hand steel pedestal housing sliding clerk drawer
    ped_shell = s3d.at(
        s3d.material(s3d.box("steel_pedestal_body", 460, 600, 520), *STEEL),
        x=780,
        y=90,
        z=0,
    )
    ped_side_l = s3d.at(
        s3d.material(s3d.box("steel_pedestal_side_l", 20, 600, 150), *STEEL),
        x=560,
        y=90,
        z=520,
    )
    ped_side_r = s3d.at(
        s3d.material(s3d.box("steel_pedestal_side_r", 20, 600, 150), *STEEL),
        x=1000,
        y=90,
        z=520,
    )
    ped_top = s3d.at(
        s3d.material(s3d.box("steel_pedestal_top", 460, 600, 32), *STEEL),
        x=780,
        y=90,
        z=668,
    )
    parts.extend([ped_shell, ped_side_l, ped_side_r, ped_top])

    drawer_box = s3d.at(
        s3d.material(s3d.box("clerk_supply_drawer", 420, 580, 136), *STEEL),
        x=780,
        y=90,
        z=526,
    )
    drawer_pull = s3d.at(
        s3d.material(s3d.box("drawer_pull_handle", 140, 16, 20), *DARK),
        x=780,
        y=386,
        z=584,
    )
    drawer_group = s3d.group("recep_drawer_group", drawer_box, drawer_pull)

    drawer_joint = s3d.joint(
        "recep_drawer_slide",
        drawer_group,
        on=s3d.bbox(ped_shell, "+Y+Z"),
        kind="prismatic",
        axis="Y",
        range=(0, 340),
    )

    return s3d.assembly("office_reception_desk", *parts, drawer_joint)
