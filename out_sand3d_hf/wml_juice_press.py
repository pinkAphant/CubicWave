"""Countertop watermelon juice press with rind-green cast base, twin chrome columns, carved catch bowl, and articulated pull-down lever."""
import sand3d as s3d

RIND_DARK = ("painted_metal", "#1F5E2E")
FLESH_RED = ("painted_metal", "#E83B4E")
CHROME = ("chrome", "#C8CFD6")
STEEL = ("brushed_steel", "#A7B0B8")
RUBBER = ("rubber", "#231B18")

BASE_W = 240
BASE_D = 300
BASE_H = 36
COL_H = 340
BRIDGE_H = 44


def build():
    parts = []
    base = s3d.at(s3d.material(s3d.box("press_base", BASE_W, BASE_D, BASE_H), *RIND_DARK), z=0)
    parts.append(base)

    with s3d.facets(12):
        col_l = s3d.at(s3d.material(s3d.cylinder("column_left", 32, COL_H), *CHROME), x=-84, y=70, z=BASE_H)
        col_r = s3d.at(s3d.material(s3d.cylinder("column_right", 32, COL_H), *CHROME), x=84, y=70, z=BASE_H)
        parts.extend([col_l, col_r])

        bowl_outer = s3d.at(s3d.material(s3d.cylinder("catch_bowl_outer", 150, 90), *STEEL), x=0, y=-30, z=BASE_H)
        bowl_cut = s3d.at(s3d.cylinder("catch_bowl_cavity", 126, 76), x=0, y=-30, z=BASE_H + 14)
        parts.append(s3d.cut(bowl_outer, bowl_cut))

        housing = s3d.at(s3d.material(s3d.cylinder("press_housing", 96, 120), *STEEL), x=0, y=-30, z=BASE_H + 220)
        plunger = s3d.at(s3d.material(s3d.cylinder("plunger_rod", 24, 80), *CHROME), x=0, y=-30, z=BASE_H + 140)
        cone = s3d.at(s3d.material(s3d.cone("press_cone", 92, 42, d2=26), *RIND_DARK), x=0, y=-30, z=BASE_H + 102)
        parts.extend([housing, plunger, cone])

    bridge = s3d.at(s3d.material(s3d.box("top_bridge", 216, 80, BRIDGE_H), *FLESH_RED), x=0, y=70, z=BASE_H + COL_H)
    neck = s3d.at(s3d.material(s3d.box("cantilever_neck", 88, 100, BRIDGE_H), *FLESH_RED), x=0, y=-20, z=BASE_H + COL_H)
    parts.extend([bridge, neck])

    lever_arm = s3d.at(s3d.material(s3d.box("lever_arm", 22, 230, 24), *CHROME), x=0, y=-45, z=BASE_H + COL_H + BRIDGE_H)
    lever_grip = s3d.at(s3d.material(s3d.box("lever_grip", 92, 32, 32), *RUBBER), x=0, y=-176, z=BASE_H + COL_H + BRIDGE_H - 4)
    lever_group = s3d.group("press_lever_group", lever_arm, lever_grip)
    s3d.joint("press_lever_joint", lever_group, on=s3d.bbox(bridge, "+Y+Z"), kind="revolute", axis="X", range=(-65, 0))
    parts.append(lever_group)

    return s3d.assembly("wml_juice_press", *parts)
