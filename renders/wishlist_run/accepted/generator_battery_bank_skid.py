"""Heavy-duty fork-pocket battery-bank skid cage with six 2V traction cells."""
import sand3d as s3d

STEEL = ("steel", "#484C52")
CELL = ("plastic", "#26282C")
COPPER = ("copper", "#C67B48")
SWITCH = ("plastic", "#C43228")


def build():
    parts = []
    # Welded angle-iron skid base frame (1100 x 1250 x 60 at z=0)
    parts.append(s3d.at(s3d.material(s3d.box("skid_base_front", 1100, 60, 60), *STEEL), y=-595, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("skid_base_back", 1100, 60, 60), *STEEL), y=595, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("skid_base_left", 60, 1130, 60), *STEEL), x=-520, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("skid_base_right", 60, 1130, 60), *STEEL), x=520, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("skid_base_cross_1", 980, 60, 60), *STEEL), y=-280, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("skid_base_cross_2", 980, 60, 60), *STEEL), y=280, z=0))

    # Four corner cage posts (z=60..960)
    for px in (-520, 520):
        for py in (-595, 595):
            parts.append(s3d.at(s3d.material(s3d.box(f"cage_post_{px}_{py}", 60, 60, 900), *STEEL), x=px, y=py, z=60))

    # Top perimeter rails (z=960..1020)
    parts.append(s3d.at(s3d.material(s3d.box("top_rail_front", 1100, 60, 60), *STEEL), y=-595, z=960))
    parts.append(s3d.at(s3d.material(s3d.box("top_rail_back", 1100, 60, 60), *STEEL), y=595, z=960))
    parts.append(s3d.at(s3d.material(s3d.box("top_rail_left", 60, 1130, 60), *STEEL), x=-520, z=960))
    parts.append(s3d.at(s3d.material(s3d.box("top_rail_right", 60, 1130, 60), *STEEL), x=520, z=960))

    # Six 2V traction cells (2 cols x 3 rows)
    with s3d.facets(10):
        for cx in (-240, 240):
            for cy in (-360, 0, 360):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"traction_cell_{cx}_{cy}", 220, 780), *CELL), x=cx, y=cy, z=60))
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"cell_terminal_{cx}_{cy}", 44, 40), *COPPER), x=cx, y=cy, z=840))

    # Copper interconnect busbars on top of cells
    parts.append(s3d.at(s3d.material(s3d.box("busbar_left", 40, 840, 20), *COPPER), x=-240, z=880))
    parts.append(s3d.at(s3d.material(s3d.box("busbar_right", 40, 840, 20), *COPPER), x=240, z=880))
    parts.append(s3d.at(s3d.material(s3d.box("busbar_cross_1", 520, 40, 20), *COPPER), y=-360, z=880))
    parts.append(s3d.at(s3d.material(s3d.box("busbar_cross_2", 520, 40, 20), *COPPER), y=360, z=880))

    # Red disconnect switch on front face
    parts.append(s3d.at(s3d.material(s3d.box("disconnect_switch", 120, 60, 140), *SWITCH), x=0, y=-640, z=420))

    return s3d.assembly("generator_battery_bank_skid", *parts)
