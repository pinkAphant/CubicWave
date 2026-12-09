"""Articulated parade lion-dance head on display stand."""
import sand3d as s3d

WALNUT = ("walnut", "#4A2C1C")
RED = ("painted_metal", "#D92626")
BRASS = ("brass", "#E2B43B")
FUR = ("fabric", "#FFF2D6")
BLACK = ("painted_metal", "#1E2025")


def build():
    parts = []
    # Tripod stand seated at z=0
    for i, (sx, sy) in enumerate([(-180, -140), (180, -140), (0, 200)]):
        leg = s3d.at(
            s3d.material(s3d.box(f"stand_leg_{i}", 44, 44, 420), *WALNUT),
            x=sx,
            y=sy,
            z=0,
        )
        parts.append(leg)

    crossbar = s3d.at(
        s3d.material(s3d.box("stand_crossbar", 420, 420, 36), *WALNUT),
        z=380,
    )
    parts.append(crossbar)

    # Wide fabric fur trim collar at base of mask
    fur_trim = s3d.at(
        s3d.material(s3d.box("lion_fur_trim", 580, 220, 180), *FUR),
        y=-120,
        z=416,
    )
    parts.append(fur_trim)

    # 540 mm red lion mask
    mask = s3d.at(
        s3d.material(s3d.box("lion_mask_head", 540, 260, 420), *RED),
        y=-20,
        z=560,
    )
    snout = s3d.at(
        s3d.material(s3d.box("lion_mask_snout", 280, 160, 180), *RED),
        y=-200,
        z=580,
    )
    nose = s3d.at(
        s3d.material(s3d.box("lion_mask_nose", 120, 40, 60), *BLACK),
        y=-280,
        z=700,
    )
    parts.extend([mask, snout, nose])

    # Brass horn on top
    horn = s3d.at(
        s3d.material(s3d.box("lion_brass_horn", 80, 80, 200), *BRASS),
        y=-20,
        z=980,
    )
    parts.append(horn)

    # Hinged lower jaw
    jaw = s3d.at(
        s3d.material(s3d.box("lion_lower_jaw", 260, 180, 60), *BRASS),
        y=-220,
        z=520,
    )
    jaw_grp = s3d.group("lion_jaw_group", jaw)
    s3d.joint(
        "jaw_hinge",
        jaw_grp,
        on=s3d.bbox(mask, "-Y-Z"),
        kind="revolute",
        axis="X",
        range=(0, 45),
    )
    parts.append(jaw_grp)

    return s3d.assembly("wf_lny_parade_lion_head_stand", *parts)
