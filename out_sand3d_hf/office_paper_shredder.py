"""Heavy-duty office cross-cut floor paper shredder with sliding bin."""
import sand3d as s3d

CHARCOAL = ("plastic", "#2A2E34")
DARK = ("plastic", "#1B1E22")
RUBBER = ("rubber", "#1E2024")
GREEN = ("light", "#36E870")
GLASS = ("glass", "#8FA8B8")


def build():
    parts = []
    with s3d.facets(8):
        for ix, cx in enumerate((-175, 175)):
            for iy, cy in enumerate((-125, 125)):
                caster = s3d.at(
                    s3d.material(s3d.cylinder(f"caster_wheel_{ix}_{iy}", 40, 24), *RUBBER),
                    x=cx - 12,
                    y=cy,
                    z=20,
                    ry=90,
                )
                parts.append(caster)

    # Hollowed cabinet walls (z=40..580) + top shredder head (z=580..680)
    base_plate = s3d.at(
        s3d.material(s3d.box("cabinet_base_plate", 420, 320, 24), *CHARCOAL),
        z=40,
    )
    back_wall = s3d.at(
        s3d.material(s3d.box("cabinet_back_wall", 420, 24, 516), *CHARCOAL),
        x=0,
        y=148,
        z=64,
    )
    left_wall = s3d.at(
        s3d.material(s3d.box("cabinet_left_wall", 24, 296, 516), *CHARCOAL),
        x=-198,
        y=-12,
        z=64,
    )
    right_wall = s3d.at(
        s3d.material(s3d.box("cabinet_right_wall", 24, 296, 516), *CHARCOAL),
        x=198,
        y=-12,
        z=64,
    )
    top_head = s3d.at(
        s3d.material(s3d.box("shredder_top_head", 420, 320, 100), *CHARCOAL),
        z=580,
    )
    throat_slit = s3d.at(
        s3d.material(s3d.box("paper_feed_throat", 280, 24, 12), *DARK),
        x=0,
        y=-20,
        z=672,
    )
    ready_led = s3d.at(
        s3d.material(s3d.box("ready_green_led", 14, 14, 10), *GREEN),
        x=140,
        y=-100,
        z=674,
    )
    parts.extend([base_plate, back_wall, left_wall, right_wall, top_head, throat_slit, ready_led])

    # Pull-out front waste-shred bin
    bin_box = s3d.at(
        s3d.material(s3d.box("waste_shred_bin", 364, 270, 490), *DARK),
        x=0,
        y=-14,
        z=70,
    )
    bin_face = s3d.at(
        s3d.material(s3d.box("bin_front_panel", 368, 22, 496), *CHARCOAL),
        x=0,
        y=-144,
        z=68,
    )
    bin_window = s3d.at(
        s3d.material(s3d.box("level_view_slot", 44, 10, 260), *GLASS),
        x=0,
        y=-154,
        z=170,
    )
    bin_handle = s3d.at(
        s3d.material(s3d.box("bin_pull_handle", 160, 14, 24), *DARK),
        x=0,
        y=-154,
        z=490,
    )
    bin_group = s3d.group("shred_bin_group", bin_box, bin_face, bin_window, bin_handle)

    bin_joint = s3d.joint(
        "shred_bin_slide",
        bin_group,
        on=s3d.bbox(back_wall, "-Y-Z"),
        kind="prismatic",
        axis="-Y",
        range=(0, 260),
    )

    return s3d.assembly("office_paper_shredder", *parts, bin_joint)
