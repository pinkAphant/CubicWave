"""Stylized low-poly wire-grid cage dunk tank with 3-step ladder (2000x1700x2550 mm)."""
import sand3d as s3d

STEEL = ("steel", "#C8CFD6")
TUB = ("plastic", "#2C78A8")
WATER = ("water", "#3AA8D8")
YELLOW = ("painted_metal", "#E8B820")


def build():
    parts = []
    # Rectangular tub (1200x900x800) with carved water cavity
    tub = s3d.box("dunk_tub", 1200, 900, 800)
    tub = s3d.at(tub, z=0)
    tub = s3d.cut(tub, s3d.at(s3d.box("tub_cavity", 1080, 780, 700), z=120))
    parts.append(s3d.material(tub, *TUB))
    parts.append(s3d.material(s3d.at(s3d.box("tub_water", 1060, 760, 560), z=140), *WATER))

    # 3-step access ladder on -X end
    for i, (sy, sz) in enumerate(((-250, 200), (-250, 450), (-250, 700))):
        parts.append(s3d.material(s3d.at(s3d.box(f"ladder_step_{i}", 200, 60, 40), x=-680, y=sy, z=sz), *STEEL))
    parts.append(s3d.material(s3d.at(s3d.box("ladder_rail_l", 40, 40, 900), x=-680, y=-330, z=0), *STEEL))
    parts.append(s3d.material(s3d.at(s3d.box("ladder_rail_r", 40, 40, 900), x=-680, y=-170, z=0), *STEEL))

    # Protective wire-grid cage: 4 corner posts + top rails + horizontal grid bars
    for i, (px, py) in enumerate(((-640, -490), (640, -490), (-640, 490), (640, 490))):
        parts.append(s3d.material(s3d.at(s3d.box(f"cage_post_{i}", 60, 60, 1750), x=px, y=py, z=800), *STEEL))
    parts.append(s3d.material(s3d.at(s3d.box("cage_rail_f", 1340, 50, 50), y=-490, z=2500), *STEEL))
    parts.append(s3d.material(s3d.at(s3d.box("cage_rail_b", 1340, 50, 50), y=490, z=2500), *STEEL))
    parts.append(s3d.material(s3d.at(s3d.box("cage_rail_l", 50, 1040, 50), x=-640, z=2500), *STEEL))
    parts.append(s3d.material(s3d.at(s3d.box("cage_rail_r", 50, 1040, 50), x=640, z=2500), *STEEL))
    for i, gz in enumerate((1150, 1500, 1850, 2200)):
        parts.append(s3d.material(s3d.at(s3d.box(f"grid_bar_f_{i}", 1280, 30, 30), y=-490, z=gz), *STEEL))
        parts.append(s3d.material(s3d.at(s3d.box(f"grid_bar_b_{i}", 1280, 30, 30), y=490, z=gz), *STEEL))
        parts.append(s3d.material(s3d.at(s3d.box(f"grid_bar_l_{i}", 30, 980, 30), x=-640, z=gz), *STEEL))
        parts.append(s3d.material(s3d.at(s3d.box(f"grid_bar_r_{i}", 30, 980, 30), x=640, z=gz), *STEEL))

    # Suspended dunk seat + trigger chain
    parts.append(s3d.material(s3d.at(s3d.box("dunk_seat", 420, 420, 60), z=1300), *YELLOW))
    parts.append(s3d.material(s3d.at(s3d.box("seat_chain", 30, 30, 1200), z=1360), *STEEL))
    return s3d.assembly("ev_dunk_tank_cage_grid_tank", *parts)
