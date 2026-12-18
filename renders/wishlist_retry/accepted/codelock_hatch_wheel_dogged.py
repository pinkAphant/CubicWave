"""Maritime watertight dogged door frame with six brass dogs and handwheel."""
import sand3d as s3d

STEEL = ("painted_metal", "#646A70")
BRASS = ("brass", "#C49A42")
DARK = ("steel", "#2B3036")
LED = ("light", "#38E89E")

W, D, H = 1150, 280, 1980


def build():
    parts = []
    # Rounded-corner steel coaming frame (1150 x 280 x 1980)
    coaming = s3d.box("watertight_coaming", W, D, H)
    coaming = s3d.at(coaming, z=0)
    opening = s3d.at(s3d.box("coaming_opening", 860, D + 40, 1720), x=0, y=0, z=130)
    coaming = s3d.cut(coaming, opening)
    parts.append(s3d.material(coaming, *STEEL))

    # Six perimeter brass locking dogs
    with s3d.facets(8):
        for dz in (320, 920, 1520):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"dog_l_{dz}", 48, 120), *BRASS), x=-490, y=-110, z=dz, rx=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"dog_r_{dz}", 48, 120), *BRASS), x=490, y=-110, z=dz, rx=90))

    # Hinged door leaf with central spoked handwheel and keypad
    door = s3d.at(s3d.material(s3d.box("dogged_door_leaf", 840, 60, 1700), *STEEL), x=0, y=-20, z=140)
    with s3d.facets(16):
        wheel = s3d.at(s3d.material(s3d.torus("handwheel_rim", 340, 34), *BRASS), x=0, y=-70, z=920, rx=90)
        hub = s3d.at(s3d.material(s3d.cylinder("handwheel_hub", 90, 60), *BRASS), x=0, y=-50, z=920, rx=90)
    spokes = [
        s3d.at(s3d.material(s3d.box("spoke_h", 320, 24, 24), *BRASS), x=0, y=-70, z=908),
        s3d.at(s3d.material(s3d.box("spoke_v", 24, 24, 320), *BRASS), x=0, y=-70, z=760),
    ]
    keypad = s3d.at(s3d.material(s3d.box("keypad_box", 140, 50, 200), *DARK), x=240, y=-70, z=1180)
    led = s3d.at(s3d.material(s3d.box("keypad_led", 60, 16, 24), *LED), x=240, y=-94, z=1320)

    leaf_grp = s3d.group("dogged_door_group", door, wheel, hub, *spokes, keypad, led)
    s3d.joint("dogged_door_hinge", leaf_grp, on=s3d.bbox(coaming, "-X-Z"), kind="revolute", axis="Z", range=(0, 105))
    parts.append(leaf_grp)

    return s3d.assembly("codelock_hatch_wheel_dogged", *parts)
