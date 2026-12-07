"""Wall-mounted 1.2 m heavy industrial warehouse exhaust fan housing with 4-blade propeller."""
import sand3d as s3d

SHROUD = ("brushed_steel", "#A4ACB4")
STEEL = ("steel", "#363C44")
BLADE = ("aluminium", "#C6CED4")


def build():
    bot = s3d.at(s3d.material(s3d.box("shroud_bottom", 1200, 340, 60), *SHROUD), z=0)
    top = s3d.at(s3d.material(s3d.box("shroud_top", 1200, 340, 60), *SHROUD), z=1140)
    left = s3d.at(s3d.material(s3d.box("shroud_left", 60, 340, 1080), *SHROUD), x=-570, z=60)
    right = s3d.at(s3d.material(s3d.box("shroud_right", 60, 340, 1080), *SHROUD), x=570, z=60)
    parts = [bot, top, left, right]

    for i, lz in enumerate((180, 340, 500, 660, 820, 980)):
        parts.append(
            s3d.at(s3d.material(s3d.box(f"rain_louver_{i}", 1080, 44, 16), *SHROUD), y=126, z=lz, rx=-22)
        )

    strut_h = s3d.at(s3d.material(s3d.box("hub_strut_horiz", 1080, 32, 32), *STEEL), y=-10, z=584)
    strut_v = s3d.at(s3d.material(s3d.box("hub_strut_vert", 32, 32, 1080), *STEEL), y=-10, z=60)
    with s3d.facets(12):
        motor_hub = s3d.at(
            s3d.material(s3d.cylinder("motor_hub", 240, 130), *STEEL),
            y=40, z=600, rx=90,
        )
        spinner = s3d.at(
            s3d.material(s3d.cylinder("impeller_nose", 140, 70), *STEEL),
            y=-74, z=600, rx=90,
        )
    parts.extend([strut_h, strut_v, motor_hub])

    # Blades shifted +16 mm in Y so they stay cleanly inside y=-170..+170 shroud
    b0 = s3d.at(s3d.material(s3d.box("fan_blade_0", 420, 16, 150), *BLADE), x=260, y=-98, z=525, rx=22)
    b1 = s3d.at(s3d.material(s3d.box("fan_blade_1", 420, 16, 150), *BLADE), x=-260, y=-98, z=525, rx=-22)
    b2 = s3d.at(s3d.material(s3d.box("fan_blade_2", 150, 16, 420), *BLADE), x=0, y=-98, z=650, ry=22)
    b3 = s3d.at(s3d.material(s3d.box("fan_blade_3", 150, 16, 420), *BLADE), x=0, y=-98, z=130, ry=-22)
    impeller_group = s3d.group("fan_impeller_group", spinner, b0, b1, b2, b3)

    s3d.joint("fan_blade_spin", impeller_group, on=s3d.bbox(motor_hub, "-Y+Z"), kind="revolute", axis="Y", range=(-360, 360))
    return s3d.assembly("ind_exhaust_louver_fan", *parts, impeller_group)
