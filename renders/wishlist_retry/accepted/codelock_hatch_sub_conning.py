"""Raised submarine conning-tower hatch turret with hinged domed cover."""
import sand3d as s3d

STEEL = ("steel", "#3E444A")
HATCH = ("painted_metal", "#525860")
KEYPAD = ("plastic", "#22262C")
LED = ("light", "#34EB66")

SKIRT_D = 1080
SKIRT_H = 540
WALL_T = 48


def build():
    parts = []
    with s3d.facets(18):
        skirt = s3d.cylinder("conning_skirt", SKIRT_D, SKIRT_H)
        skirt = s3d.at(skirt, z=0)
        skirt = s3d.shell(skirt, WALL_T, open="+Z")
        parts.append(s3d.material(skirt, *STEEL))

        # Welded grab handles on skirt sides
        for side, hx in [("left", -540), ("right", 540)]:
            handle = s3d.at(s3d.box(f"grab_handle_{side}", 40, 160, 220), x=hx, z=160)
            parts.append(s3d.material(handle, *STEEL))

        # Hinged domed hatch cover + external keypad
        cover = s3d.dome("conning_hatch_cover", SKIRT_D, 140)
        cover = s3d.at(cover, z=SKIRT_H)
        cover = s3d.material(cover, *HATCH)

        keypad = s3d.at(s3d.box("hatch_keypad", 160, 120, 48), x=0, y=-320, z=SKIRT_H + 20)
        keypad = s3d.material(keypad, *KEYPAD)
        led = s3d.at(s3d.box("hatch_led", 48, 24, 16), x=0, y=-380, z=SKIRT_H + 36)
        led = s3d.material(led, *LED)

        lid_grp = s3d.group("conning_lid_group", cover, keypad, led)
        hinge = s3d.joint(
            "conning_lid_hinge",
            lid_grp,
            on=s3d.bbox(skirt, "+Y+Z"),
            kind="revolute",
            axis="Y",
            range=(0, 95),
        )

    return s3d.assembly("codelock_hatch_sub_conning", *parts, hinge)
