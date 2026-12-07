"""Vintage retro tabletop oscillating desk fan with 12-gon chrome cage and 4-blade rotor."""
import sand3d as s3d

SEAFOAM = ("painted_metal", "#5C9C92")
CHROME = ("chrome", "#D4D9DF")
ALU = ("aluminium", "#C6CCD2")
WHITE = ("plastic", "#ECEAE4")


def build():
    base = s3d.at(s3d.material(s3d.box("fan_base", 180, 210, 32), *SEAFOAM), z=0)
    btn_1 = s3d.at(s3d.material(s3d.box("speed_btn_1", 20, 18, 12), *WHITE), x=-34, y=-64, z=28)
    btn_2 = s3d.at(s3d.material(s3d.box("speed_btn_2", 20, 18, 12), *WHITE), x=0, y=-64, z=28)
    btn_3 = s3d.at(s3d.material(s3d.box("speed_btn_3", 20, 18, 12), *WHITE), x=34, y=-64, z=28)
    neck = s3d.at(s3d.material(s3d.box("fan_neck", 40, 44, 150), *SEAFOAM), y=24, z=32)
    parts = [base, btn_1, btn_2, btn_3, neck]

    with s3d.facets(10):
        motor = s3d.at(s3d.material(s3d.cylinder("motor_housing", 88, 110), *SEAFOAM), y=74, z=230, rx=90)
    with s3d.facets(12):
        cage_ring = s3d.at(s3d.material(s3d.tube("chrome_cage_ring", 280, 256, 36), *CHROME), y=-20, z=230, rx=90)
    strut_v = s3d.at(s3d.material(s3d.box("cage_strut_vert", 14, 14, 260), *CHROME), y=-34, z=100)
    strut_h = s3d.at(s3d.material(s3d.box("cage_strut_horiz", 260, 14, 14), *CHROME), y=-34, z=223)
    head_group = s3d.group("fan_head_group", motor, cage_ring, strut_v, strut_h)

    with s3d.facets(8):
        hub = s3d.at(s3d.material(s3d.cylinder("rotor_hub", 56, 32), *ALU), y=-22, z=230, rx=90)
    b0 = s3d.at(s3d.material(s3d.box("fan_blade_0", 96, 12, 36), *ALU), x=68, y=-34, z=212, rx=18)
    b1 = s3d.at(s3d.material(s3d.box("fan_blade_1", 96, 12, 36), *ALU), x=-68, y=-34, z=212, rx=-18)
    b2 = s3d.at(s3d.material(s3d.box("fan_blade_2", 36, 12, 96), *ALU), x=0, y=-34, z=252, ry=18)
    b3 = s3d.at(s3d.material(s3d.box("fan_blade_3", 36, 12, 96), *ALU), x=0, y=-34, z=114, ry=-18)
    blade_group = s3d.group("fan_blade_group", hub, b0, b1, b2, b3)

    s3d.joint("head_oscillate", head_group, on=s3d.bbox(neck, "+Y+Z"), kind="revolute", axis="Z", range=(-45, 45))
    s3d.joint("blade_spin", blade_group, on=s3d.bbox(neck, "-Y+Z"), kind="revolute", axis="Y", range=(0, 360))

    return s3d.assembly("tech_desk_fan_oscillating", *parts, head_group, blade_group)
