"""Rooftop industrial matte_black bulkhead hatch seated at z=0."""
import sand3d as s3d

BLACK = ("painted_metal", "#22252A")
ALUM = ("aluminium", "#C4CBD1")
STEEL = ("steel", "#383D43")


def build():
    parts = []
    # Matte black sloped rooftop stair bulkhead housing (1300 x 1450 x 1600)
    base_plate = s3d.at(s3d.material(s3d.box("bulkhead_base", 1300, 1450, 80), *BLACK), z=0)
    wall_l = s3d.at(s3d.material(s3d.box("bulkhead_wall_l", 80, 1450, 1320), *BLACK), x=-610, z=80)
    wall_r = s3d.at(s3d.material(s3d.box("bulkhead_wall_r", 80, 1450, 1320), *BLACK), x=610, z=80)
    wall_b = s3d.at(s3d.material(s3d.box("bulkhead_wall_b", 1140, 80, 1320), *BLACK), y=685, z=80)
    roof = s3d.at(s3d.material(s3d.wedge("bulkhead_roof", 1300, 1450, 200, top=420), *ALUM), z=1400)
    parts.extend([base_plate, wall_l, wall_r, wall_b, roof])

    # Brushed aluminum access door + steel handle
    door = s3d.at(s3d.material(s3d.box("access_door", 760, 40, 1240), *ALUM), y=-705, z=80)
    handle = s3d.at(s3d.material(s3d.box("door_handle", 30, 60, 120), *STEEL), x=300, y=-740, z=720)
    parts.extend([door, handle])

    return s3d.assembly("roof_blk_bulkhead_hatch", *parts)
