"""Summer boardwalk watermelon-slice vendor pushcart with spoked wheels, ice well cavity, striped awning, and sliding cash drawer."""
import sand3d as s3d

RIND_DARK = ("painted_metal", "#1F5E2E")
RIND_LIGHT = ("painted_metal", "#7BC45A")
FLESH_RED = ("painted_metal", "#E83B4E")
BRASS = ("brass", "#D8A84E")
STEEL = ("steel", "#5C636B")
RUBBER = ("rubber", "#2A2D30")

WHEEL_D = 420
CHASSIS_Z = 210


def build():
    parts = []
    with s3d.facets(12):
        axle = s3d.at(s3d.material(s3d.cylinder("wheel_axle_rod", 28, 1020), *STEEL), x=-510, y=-80, z=210, ry=90)
        parts.append(axle)
        for side, wx in [("left", -490), ("right", 490)]:
            rim = s3d.at(s3d.material(s3d.tube(f"wheel_rim_{side}", WHEEL_D, WHEEL_D - 56, 44), *RUBBER), x=wx - 22, y=-80, z=210, ry=90)
            hub = s3d.at(s3d.material(s3d.cylinder(f"wheel_hub_{side}", 72, 56), *BRASS), x=wx - 28, y=-80, z=210, ry=90)
            spoke_v = s3d.at(s3d.material(s3d.box(f"wheel_spoke_v_{side}", 24, 24, WHEEL_D - 60), *STEEL), x=wx, y=-80, z=28)
            spoke_h = s3d.at(s3d.material(s3d.box(f"wheel_spoke_h_{side}", 24, WHEEL_D - 60, 24), *STEEL), x=wx, y=-80, z=198)
            parts.extend([rim, hub, spoke_v, spoke_h])

    for i, lx in enumerate([-360, 360]):
        parts.append(s3d.at(s3d.material(s3d.box(f"support_leg_{i}", 44, 44, CHASSIS_Z), *STEEL), x=lx, y=210, z=0))

    chassis = s3d.at(s3d.material(s3d.box("cart_chassis", 920, 560, 36), *RIND_DARK), z=CHASSIS_Z)
    parts.append(chassis)

    cab_outer = s3d.at(s3d.material(s3d.box("cart_cabinet_body", 880, 520, 500), *RIND_LIGHT), z=CHASSIS_Z + 36)
    ice_well = s3d.at(s3d.box("ice_well_cavity", 480, 420, 180), x=-160, y=0, z=CHASSIS_Z + 36 + 320)
    cabinet = s3d.cut(cab_outer, ice_well)
    parts.append(cabinet)

    sign = s3d.at(s3d.material(s3d.box("melon_front_sign", 420, 18, 220), *FLESH_RED), x=-140, y=-269, z=CHASSIS_Z + 180)
    push_arm_f = s3d.at(s3d.material(s3d.box("push_handle_arm_f", 60, 28, 28), *BRASS), x=460, y=-200, z=CHASSIS_Z + 502)
    push_arm_b = s3d.at(s3d.material(s3d.box("push_handle_arm_b", 60, 28, 28), *BRASS), x=460, y=200, z=CHASSIS_Z + 502)
    push_bar = s3d.at(s3d.material(s3d.box("push_handle_bar", 40, 480, 32), *BRASS), x=480, y=0, z=CHASSIS_Z + 500)
    parts.extend([sign, push_arm_f, push_arm_b, push_bar])

    drawer_box = s3d.at(s3d.material(s3d.box("cash_drawer_box", 280, 360, 110), *RIND_DARK), x=240, y=-270, z=CHASSIS_Z + 360)
    drawer_pull = s3d.at(s3d.material(s3d.box("cash_drawer_pull", 90, 24, 24), *BRASS), x=240, y=-462, z=CHASSIS_Z + 403)
    drawer_group = s3d.group("cash_drawer_group", drawer_box, drawer_pull)
    s3d.joint("cash_drawer_slide", drawer_group, on=s3d.bbox(cabinet, "-Y"), kind="prismatic", axis="-Y", range=(0, 240))
    parts.append(drawer_group)

    pole_z = CHASSIS_Z + 536
    for i, (px, py) in enumerate([(-410, -230), (410, -230), (-410, 230), (410, 230)]):
        parts.append(s3d.at(s3d.material(s3d.box(f"canopy_pole_{i}", 32, 32, 680), *BRASS), x=px, y=py, z=pole_z))

    roof_z = pole_z + 680
    for i, sx in enumerate([-300, -100, 100, 300]):
        mat = FLESH_RED if i % 2 == 0 else RIND_DARK
        parts.append(s3d.at(s3d.material(s3d.box(f"awning_panel_{i}", 200, 620, 36), *mat), x=sx, y=0, z=roof_z))

    return s3d.assembly("wml_snack_cart", *parts)
