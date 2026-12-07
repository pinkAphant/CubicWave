"""Chunky early-2000s matte-black rubberized workstation laptop."""
import sand3d as s3d

MATTE_BLACK = ("plastic", "#22252A")
KEY_DARK = ("plastic", "#17191D")
CRIMSON = ("rubber", "#DC342D")
GLASS = ("glass", "#1A222C")


def build():
    base = s3d.at(
        s3d.material(s3d.box("laptop_thick_base", 340, 250, 24), *MATTE_BLACK),
        x=0,
        y=-10,
        z=0,
    )
    battery_bulge = s3d.at(
        s3d.material(s3d.box("rear_battery_bulge", 280, 26, 24), *MATTE_BLACK),
        x=0,
        y=122,
        z=0,
    )
    kbd = s3d.at(
        s3d.material(s3d.box("stepped_keyboard", 296, 114, 10), *KEY_DARK),
        x=0,
        y=24,
        z=18,
    )
    mouse_btns = s3d.at(
        s3d.material(s3d.box("trackpoint_buttons", 96, 24, 10), *KEY_DARK),
        x=0,
        y=-54,
        z=18,
    )
    with s3d.facets(8):
        trackpoint = s3d.at(
            s3d.material(s3d.cylinder("crimson_trackpoint_nub", 12, 10), *CRIMSON),
            x=0,
            y=24,
            z=20,
        )

    # Upper lid (20 mm thick at z=28..48)
    lid_bezel = s3d.at(
        s3d.material(s3d.box("laptop_lid_bezel", 340, 250, 20), *MATTE_BLACK),
        x=0,
        y=-10,
        z=28,
    )
    screen_glass = s3d.at(
        s3d.material(s3d.box("display_screen_glass", 304, 212, 6), *GLASS),
        x=0,
        y=-6,
        z=26,
    )
    lid_group = s3d.group("retro_lid_group", lid_bezel, screen_glass)

    lid_joint = s3d.joint(
        "lid_hinge",
        lid_group,
        on=s3d.bbox(base, "+Y+Z"),
        kind="revolute",
        axis="X",
        range=(0, 170),
    )

    return s3d.assembly(
        "tech_laptop_retro_thick",
        base,
        battery_bulge,
        kbd,
        mouse_btns,
        trackpoint,
        lid_joint,
    )
