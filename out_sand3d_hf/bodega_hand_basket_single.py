"""Single grabbable retail shopping hand basket seated at z=0."""
import sand3d as s3d

RED = ("plastic", "#D43830")
BLACK = ("plastic", "#23262A")


def _u_handle(prefix, x_side):
    arm_f = s3d.at(s3d.material(s3d.box(f"{prefix}_arm_f", 16, 16, 26), *BLACK), x=x_side, y=-100, z=190)
    arm_b = s3d.at(s3d.material(s3d.box(f"{prefix}_arm_b", 16, 16, 26), *BLACK), x=x_side, y=100, z=190)
    grip = s3d.at(s3d.material(s3d.box(f"{prefix}_grip", 24, 224, 18), *BLACK), x=x_side, y=0, z=212)
    return s3d.group(f"{prefix}_group", arm_f, arm_b, grip)


def build():
    # Red plastic tub hollowed inside with s3d.cut() (12 mm wall)
    outer = s3d.at(s3d.material(s3d.box("basket_tub", 440, 310, 200), *RED), z=0)
    cavity = s3d.at(s3d.box("basket_cavity", 408, 278, 210), z=14)
    tub = s3d.cut(outer, cavity)

    # Twin pivoting black plastic U-handles hinged on top rim lugs
    hl_grp = _u_handle("handle_l", -196)
    hinge_l = s3d.joint(
        "handle_l",
        hl_grp,
        on=s3d.bbox(tub, "-X+Z"),
        kind="revolute",
        axis="Y",
        range=(-85, 85),
    )

    hr_grp = _u_handle("handle_r", 196)
    hinge_r = s3d.joint(
        "handle_r",
        hr_grp,
        on=s3d.bbox(tub, "+X+Z"),
        kind="revolute",
        axis="Y",
        range=(-85, 85),
    )

    return s3d.assembly("bodega_hand_basket_single", tub, hinge_l, hinge_r)
