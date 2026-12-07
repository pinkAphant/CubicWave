"""Modern rectangular charcoal step trash bin with hinged pedal and lid."""
import sand3d as s3d

BIN_W = 420
BIN_D = 304
BODY_H = 630
WALL_T = 14
CHARCOAL = ("painted_metal", "#343A40")
STEEL = ("brushed_steel", "#CDD2D8")


def build():
    outer = s3d.at(
        s3d.material(s3d.extrude("bin_body", s3d.rect(BIN_W, BIN_D, chamfer=16), BODY_H), *CHARCOAL),
        y=8, z=0,
    )
    cavity = s3d.at(
        s3d.box("bin_cavity", BIN_W - 2 * WALL_T, BIN_D - 2 * WALL_T, BODY_H - 20),
        y=8, z=20,
    )
    bin_body = s3d.cut(outer, cavity)

    lid_main = s3d.at(
        s3d.material(s3d.extrude("lid_main", s3d.rect(BIN_W, BIN_D, chamfer=16), 20), *CHARCOAL),
        y=8, z=BODY_H,
    )
    lid_crown = s3d.at(
        s3d.material(s3d.extrude("lid_crown", s3d.rect(BIN_W - 18, BIN_D - 18, chamfer=12), 10), *CHARCOAL),
        y=8, z=BODY_H + 20,
    )
    lid_group = s3d.group("lid_group", lid_main, lid_crown)

    # Offset pedal_arm and pedal_pad in Y and Z so no faces are coplanar
    pedal_arm = s3d.at(
        s3d.material(s3d.box("pedal_arm", 60, 24, 12), *CHARCOAL),
        y=-136, z=8,
    )
    pedal_pad = s3d.at(
        s3d.material(s3d.box("pedal_pad", 170, 28, 14), *STEEL),
        y=-146, z=14,
    )
    pedal_group = s3d.group("pedal_group", pedal_arm, pedal_pad)

    s3d.joint(
        "step_pedal_hinge",
        pedal_group,
        on=s3d.bbox(bin_body, "-Y-Z"),
        kind="revolute",
        axis="X",
        range=(-15, 0),
    )
    s3d.joint(
        "lid_hinge",
        lid_group,
        on=s3d.bbox(bin_body, "+Y+Z"),
        kind="revolute",
        axis="X",
        range=(0, 88),
    )
    return s3d.assembly("kit_trash_bin_rect_step", bin_body, lid_group, pedal_group)
