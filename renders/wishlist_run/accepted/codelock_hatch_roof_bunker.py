"""Raised concrete-curb bunker roof hatch with domed steel lid and spring counterbalances."""
import sand3d as s3d

CONCRETE = ("concrete", "#8D8C87")
STEEL = ("painted_metal", "#4C583E")
DARK_STEEL = ("steel", "#2A2E33")
LED = ("light", "#44DD66")


def build():
    parts = []
    # 200 mm concrete coaming collar (1200 x 1200 x 200)
    collar_outer = s3d.at(s3d.material(s3d.box("hatch_curb", 1200, 1200, 200), *CONCRETE), z=0)
    collar_cut = s3d.at(s3d.box("hatch_curb_cut", 960, 960, 220), z=-10)
    parts.append(s3d.cut(collar_outer, collar_cut))

    # Keypad with green LED on front curb face
    keypad = s3d.at(s3d.material(s3d.box("keypad_box", 140, 40, 160), *DARK_STEEL), x=320, y=-610, z=20)
    led = s3d.at(s3d.material(s3d.box("keypad_led", 40, 12, 24), *LED), x=320, y=-632, z=120)
    parts.extend([keypad, led])

    # Spring counterbalance cylinders on left & right
    with s3d.facets(8):
        for side, sx in [("left", -540), ("right", 540)]:
            spring = s3d.at(
                s3d.material(s3d.cylinder(f"counterbalance_{side}", 60, 240), *DARK_STEEL),
                x=sx, y=0, z=180,
            )
            parts.append(spring)

    # Hinged domed steel hatch lid (z=200..320)
    lid_plate = s3d.at(s3d.material(s3d.box("hatch_lid_plate", 1040, 1040, 40), *STEEL), z=200)
    lid_dome = s3d.at(s3d.material(s3d.dome("hatch_lid_dome", 960, 80), *STEEL), z=240)
    lid_group = s3d.group("roof_hatch_lid_group", lid_plate, lid_dome)

    hinge = s3d.joint(
        "roof_hatch_hinge",
        lid_group,
        on=s3d.bbox(collar_outer, "+Y+Z"),
        kind="revolute",
        axis="X",
        range=(0, 100),
    )

    return s3d.assembly("codelock_hatch_roof_bunker", *parts, hinge)
