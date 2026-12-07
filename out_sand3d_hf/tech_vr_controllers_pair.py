"""Matched left and right VR motion controllers seated upright at z=0."""
import sand3d as s3d

GRIP = ("plastic", "#25282E")
HALO = ("glossy_plastic", "#E8EAEE")
STICK = ("rubber", "#3A3E46")
PIP = ("light", "#3BA4FF")


def _controller(prefix, x_off):
    # Flat-bottomed ergonomic grip + heel at z=0 (spans y=-10..+42)
    with s3d.facets(8):
        grip = s3d.at(
            s3d.material(s3d.cylinder(f"{prefix}_grip", 42, 106), *GRIP),
            x=x_off,
            y=21,
            z=0,
        )
        thumbstick = s3d.at(
            s3d.material(s3d.cylinder(f"{prefix}_stick", 18, 14), *STICK),
            x=x_off,
            y=12,
            z=102,
        )

    # Trigger paddle
    trigger = s3d.at(
        s3d.material(s3d.box(f"{prefix}_trigger", 14, 28, 28), *STICK),
        x=x_off,
        y=-6,
        z=60,
    )

    # 12-gon tracking halo ring (110 mm dia -> left & right touch at x=0, total span 220 mm, top at z=136)
    with s3d.facets(12):
        halo = s3d.at(
            s3d.material(s3d.tube(f"{prefix}_halo", 110, 82, 16), *HALO),
            x=x_off,
            y=-24,
            z=104,
            rx=18,
        )

    # Blue light tracking pip anchored directly on halo front rim
    pip = s3d.at(
        s3d.material(s3d.box(f"{prefix}_pip", 12, 12, 12), *PIP),
        x=x_off,
        y=-72,
        z=108,
    )

    return [grip, thumbstick, trigger, halo, pip]


def build():
    left = _controller("ctrl_left", -55)
    right = _controller("ctrl_right", 55)
    return s3d.assembly("tech_vr_controllers_pair", *left, *right)
