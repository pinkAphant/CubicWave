"""Articulated parade lion-dance head on walnut tripod stand."""
import sand3d as s3d

WALNUT = ("walnut", "#4A2C1C")
RED = ("painted_metal", "#D92626")
BRASS = ("brass", "#E2B43B")
FUR = ("fabric", "#FFF2D6")
EYE = ("glossy_plastic", "#14161A")


def build():
    parts = []
    # Walnut tripod stand (580 x 620 x 420)
    for sx in (-250, 250):
        for sy in (-270, 270):
            parts.append(s3d.at(s3d.material(s3d.box(f"stand_leg_{sx}_{sy}", 44, 44, 420), *WALNUT), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stand_crossbar", 540, 44, 44), *WALNUT), y=270, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("stand_crown", 580, 620, 44), *WALNUT), z=420))

    # Wide cream fur ruff collar seated on stand_crown
    with s3d.facets(12):
        ruff = s3d.at(s3d.material(s3d.cylinder("lion_fur_ruff", 540, 120), *FUR), z=464)
        parts.append(ruff)

    # Red painted_metal lion mask head (540 mm wide)
    mask = s3d.at(s3d.material(s3d.box("lion_mask_head", 540, 420, 360), *RED), y=40, z=580)
    brow = s3d.at(s3d.material(s3d.box("lion_brow_ridge", 560, 80, 64), *BRASS), y=-180, z=840)
    parts.extend([mask, brow])

    for sx in (-140, 140):
        parts.append(s3d.at(s3d.material(s3d.box(f"lion_eye_{sx}", 72, 24, 56), *EYE), x=sx, y=-176, z=800))
        parts.append(s3d.at(s3d.material(s3d.box(f"lion_ear_{sx}", 110, 44, 140), *BRASS), x=sx, y=60, z=940))

    # Brass horn on top reaching z=1180
    with s3d.facets(8):
        horn = s3d.at(s3d.material(s3d.cone("lion_brass_horn", 120, 240, d2=24), *BRASS), y=40, z=940)
        parts.append(horn)

    # Hinged lower jaw
    jaw = s3d.at(s3d.material(s3d.box("lion_lower_jaw", 460, 260, 90), *RED), y=-160, z=520)
    jaw_teeth = s3d.at(s3d.material(s3d.box("lion_jaw_teeth", 380, 36, 40), *FUR), y=-290, z=610)
    jaw_grp = s3d.group("lion_jaw_group", jaw, jaw_teeth)
    s3d.joint("jaw_hinge", jaw_grp, on=s3d.bbox(mask, "-Y-Z"), axis="X", range=(0, 42))
    parts.append(jaw_grp)

    return s3d.assembly("wf_lny_parade_lion_head_stand", *parts)
