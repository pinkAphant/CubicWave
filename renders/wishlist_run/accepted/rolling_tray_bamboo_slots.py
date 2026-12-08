"""Multi-compartment `pine` (#b8945c) bamboo rolling board seated at z=0 with magnetic corner rest, 4 tool sockets, and ash cup."""
import sand3d as s3d

BAMBOO = ("pine", "#b8945c")
STEEL = ("brushed_steel", "#b8c0c8")
CERAMIC = ("ceramic", "#f0ede5")


def build():
    parts = []
    board = s3d.at(s3d.material(s3d.box("rolling_board", 300, 200, 24), *BAMBOO), z=0)
    parts.append(board)
    with s3d.facets(8):
        for i, x in enumerate((-100, -50, 0, 50)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tool_socket_{i}", 24, 10), *BAMBOO), x=x, y=-65, z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ash_cup", 48, 20), *CERAMIC), x=100, y=50, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("magnetic_rest", 30, 30, 10), *STEEL), x=-125, y=70, z=24))
    return s3d.assembly("rolling_tray_bamboo_slots", *parts)
