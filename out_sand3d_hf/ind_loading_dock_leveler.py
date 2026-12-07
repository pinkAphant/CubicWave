"""3 m heavy steel warehouse loading-dock hydraulic pit leveler (3000x2400x480 mm).

Concrete rear curb + side cheeks, twin rubber dock bumpers, under-deck hydraulic
ram, yellow toe-guards, treadplate deck ramp (dock_ramp_hinge), folding nose lip
(dock_lip_hinge).
"""
import sand3d as s3d

CONCRETE = ("concrete", "#9A9DA2")
STEEL = ("brushed_steel", "#5C646C")
YELLOW = ("painted_metal", "#E8B420")
RUBBER = ("rubber", "#1D1F22")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("pit_curb_rear", 2900, 200, 480), *CONCRETE), y=-1100, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("pit_cheek_l", 220, 2330, 340), *CONCRETE), x=1390, y=-25, z=4))
    parts.append(s3d.at(s3d.material(s3d.box("pit_cheek_r", 220, 2330, 340), *CONCRETE), x=-1390, y=-25, z=4))
    parts.append(s3d.at(s3d.material(s3d.box("dock_bumper_l", 340, 120, 220), *RUBBER), x=1130, y=1140, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("dock_bumper_r", 340, 120, 220), *RUBBER), x=-1130, y=1140, z=40))
    parts.append(s3d.at(s3d.material(s3d.cylinder("hydraulic_ram", 110, 240), *STEEL), ry=90, x=1120, y=-600, z=380))
    parts.append(s3d.chamfer(s3d.at(s3d.material(s3d.box("toe_guard_l", 60, 1500, 290), *YELLOW), x=1270, z=40), 8))
    parts.append(s3d.chamfer(s3d.at(s3d.material(s3d.box("toe_guard_r", 60, 1500, 290), *YELLOW), x=-1270, z=40), 8))

    deck = s3d.at(s3d.material(s3d.box("deck_ramp", 2520, 1970, 90), *STEEL), y=-15, z=390)
    s3d.joint("dock_ramp_hinge", deck, on=s3d.bbox(parts[0], "+Y+Z"), kind="revolute", axis="X", range=(-8, 12))
    parts.append(deck)

    lip = s3d.at(s3d.material(s3d.box("bridge_lip", 2480, 335, 62), *STEEL), y=822, z=414)
    lip = s3d.chamfer(lip, 10)
    s3d.joint("dock_lip_hinge", lip, on=s3d.bbox(parts[0], "+Y+Z"), kind="revolute", axis="X", range=(-85, 0))
    parts.append(lip)

    return s3d.assembly("ind_loading_dock_leveler", *parts)
