"""Raised submarine conning-tower hatch turret with hinged domed lid."""
import sand3d as s3d

STEEL = ("steel", "#3E444A")
LID = ("painted_metal", "#525860")
KEYPAD = ("plastic", "#22262C")
LED = ("light", "#38E868")


def build():
    parts = []
    with s3d.facets(18):
        skirt = s3d.at(s3d.material(s3d.cylinder("conning_skirt", 1020, 540), *STEEL), z=0)
        flange = s3d.at(s3d.material(s3d.cylinder("base_flange", 1100, 40), *STEEL), z=0)
        parts.extend([skirt, flange])

    for i, (hx, hy) in enumerate([(520, -160), (520, 160), (-520, -160), (-520, 160)]):
        parts.append(s3d.at(s3d.material(s3d.box(f"grab_handle_{i}", 40, 120, 40), *STEEL), x=hx, y=hy, z=280))

    with s3d.facets(18):
        lid_dome = s3d.at(s3d.material(s3d.dome("conning_lid_dome", 1020, 140), *LID), z=540)
        keypad = s3d.at(s3d.material(s3d.box("hatch_keypad", 140, 100, 48), *KEYPAD), x=320, y=-220, z=620)
        led = s3d.at(s3d.material(s3d.box("keypad_led", 40, 20, 16), *LED), x=320, y=-270, z=640)

    lid_grp = s3d.group("conning_lid_group", lid_dome, keypad, led)
    s3d.joint("conning_lid_hinge", lid_grp, on=s3d.bbox(skirt, "+X+Z"), kind="revolute", axis="Y", range=(0, 95))
    parts.append(lid_grp)

    return s3d.assembly("codelock_hatch_sub_conning", *parts)
