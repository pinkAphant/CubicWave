"""Drag-strip starting Christmas-tree light pole with stacked pre-stage lamps."""
import sand3d as s3d

STEEL = ("steel", "#26282C")
LIGHT = ("light", "#FFE88A")
AMBER = ("light", "#FFAA2B")
GREEN = ("light", "#2BE860")
RED = ("light", "#FF3B30")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cross_base_x", 64, 680), *STEEL), x=-340, z=32, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cross_base_y", 64, 680), *STEEL), y=-340, z=32, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast_base", 140, 80), *STEEL), z=64))
        parts.append(s3d.at(s3d.material(s3d.cylinder("main_mast", 72, 2240), *STEEL), z=80))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast_cap", 96, 40), *STEEL), z=2320))

    # Stacked pre-stage Christmas-tree light pods (680 mm wide)
    for i, (mat, z_pos) in enumerate([(AMBER, 1480), (AMBER, 1680), (GREEN, 1880), (RED, 2080), (LIGHT, 2280)]):
        parts.append(s3d.at(s3d.material(s3d.box(f"lamp_pod_{i}", 120, 120, 120), *mat), z=z_pos))

    return s3d.assembly("pit_lane_drag_christmas_tree", *parts)
