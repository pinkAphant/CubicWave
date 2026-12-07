"""Single composed 3 x 6 m bascule leaf with a real revolute body.

The 6 m vehicle deck, both sidewalks, outer fences, steel arms, and concrete
counterweights rotate together about the transverse X hinge. The leaf is one
bounded module; a crossing instantiates fixed spans and a second leaf separately.
"""
import sand3d as s3d
from c12_bridge_common import vehicle_deck, sidewalk, fence, CONCRETE, DARK_STEEL, STEEL

PIECE_META = {
    "colliderMode": "trimesh",
    "mass_kg": {"drawbridge_leaf_hinge": 24000.0},
    # Current GLB inertia about X is 195738.179554 kg m^2; its centre of mass is
    # (0, 0.457767, -2.546612) m relative to the hinge. Size the motor for less
    # than 0.005 rad static gravity sag, then damp the actual rotational inertia
    # at ratio 1.5 instead of using the small generic hinge placeholder.
    "joint_drives": {"drawbridge_leaf_hinge": {
        "stiffness": 121836806.48,
        "damping": 14650359.46,
    }},
    "roles": {"drawbridge_leaf_hinge": "drawbridge_leaf"},
    "node_extras": {"drawbridge_leaf_hinge": {"closedTargetRad": 0.0, "defaultOpenTargetRad": 1.308996939, "counterweightIncludedInMass": True}},
    "scene_extras": {"placementClass": "c12", "jointAxis": "X", "closedRoadTopMm": 400},
}


def build():
    moving = []
    deck = vehicle_deck("leaf_vehicle_deck", underside=10)
    s3d.at(deck, y=500, z=0)  # Y -2500..3500, road top Z=400
    moving.append(deck)
    for sx, side in ((-1, "left"), (1, "right")):
        walk = sidewalk(f"leaf_sidewalk_{side}", underside=10)
        s3d.at(walk, x=sx * 1875, y=500, z=0, rz=180 if sx < 0 else 0)
        moving.append(walk)
        rail = fence(f"leaf_fence_{side}")
        s3d.at(rail, x=sx * 2300, y=500, z=400)
        moving.append(rail)
    for sx, side in ((-1, "left"), (1, "right")):
        moving.append(s3d.material(s3d.at(s3d.box(f"counterweight_{side}", 500, 1000, 1600), x=sx * 2050, y=-3000, z=4400), *CONCRETE))
        moving.append(s3d.material(s3d.at(s3d.box(f"counterweight_arm_{side}", 150, 600, 220), x=sx * 2300, y=-2700, z=4400), *DARK_STEEL))
        moving.append(s3d.material(s3d.at(s3d.box(f"counterweight_mast_{side}", 100, 200, 4000), x=sx * 2325, y=-2400, z=400), *DARK_STEEL))
    leaf = s3d.group("bascule_leaf_body", *moving)

    bearing = s3d.material(s3d.at(s3d.box("trunnion_bearing", 3000, 400, 400), y=-2700, z=0), *STEEL)
    s3d.joint("drawbridge_leaf_hinge", leaf, on=s3d.bbox(bearing, "+Y+Z"), kind="revolute", axis="X", range=(0, 75))
    return s3d.assembly("c12_drawbridge_leaf_3x6", bearing, leaf)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_drawbridge_leaf_3x6.glb")
