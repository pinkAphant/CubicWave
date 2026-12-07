"""Shared three-storey C12 glass elevator generator.

All dimensions are authored in millimetres, Z-up. The 0 / 3000 / 6000 mm
`elevator_lift` coordinates place the cab sill flush with the three landing
sills. Cab enclosure pieces use separate, driven lock joints so the exporter
does not collapse the enterable cab into one solid convex hull.
"""
import math

import sand3d as s3d

STOREYS_MM = (0, 3000, 6000)
SHAFT_HEIGHT = 9000
CAB_DOOR_HEIGHT = 2200
CAB_ENCLOSURE_HEIGHT = 2500
LOCK_TRAVEL_MM = 1

STEEL = ("brushed_steel", "#31445c")
DARK_STEEL = ("steel", "#152238")
GLASS = ("glass", "#78ddef")
CAB_GLASS = ("glass", "#b5f2ff")
CONTROL = ("light", "#ffbf47")


def _box(name, w, d, h, x=0, y=0, z=0, material=STEEL, **mat_kwargs):
    ob = s3d.at(s3d.box(name, w, d, h), x=x, y=y, z=z)
    return s3d.material(ob, *material, **mat_kwargs)


def _lock(name, child, cab_floor):
    # Sand3D rejects an empty range. One millimetre is the authoring clearance;
    # the exported drive holds target 0 and the joint has no controller input.
    return s3d.joint(
        name,
        child,
        on=s3d.bbox(cab_floor, "+Z"),
        kind="prismatic",
        axis="Z",
        range=(0, LOCK_TRAVEL_MM),
    )


def _slide(name, child, parent, axis, travel):
    return s3d.joint(
        name,
        child,
        on=s3d.bbox(parent, "+Z"),
        kind="prismatic",
        axis=axis,
        range=(0, travel),
    )


def joint_names():
    names = ["elevator_lift"]
    names += [f"landing_{floor}_door_{side}_slide" for floor in range(3) for side in ("left", "right")]
    names += [
        "lift_cab_back_lock",
        "lift_cab_door_left_slide",
        "lift_cab_door_right_slide",
        "lift_cab_front_left_lock",
        "lift_cab_front_right_lock",
        "lift_cab_left_lock",
        "lift_cab_right_lock",
        "lift_cab_roof_lock",
    ]
    return names


def piece_meta(size):
    opening = 1200 if size == 3000 else 2400
    cab = size - 500
    masses = {
        "elevator_lift": 520.0 if size == 3000 else 940.0,
        "lift_cab_back_lock": 170.0 if size == 3000 else 300.0,
        "lift_cab_left_lock": 150.0 if size == 3000 else 270.0,
        "lift_cab_right_lock": 150.0 if size == 3000 else 270.0,
        "lift_cab_roof_lock": 130.0 if size == 3000 else 260.0,
        "lift_cab_front_left_lock": 60.0,
        "lift_cab_front_right_lock": 60.0,
        "lift_cab_door_left_slide": 42.0 if size == 3000 else 76.0,
        "lift_cab_door_right_slide": 42.0 if size == 3000 else 76.0,
    }
    for floor in range(3):
        for side in ("left", "right"):
            masses[f"landing_{floor}_door_{side}_slide"] = 38.0 if size == 3000 else 68.0
    roles = {"elevator_lift": "elevator_cab_floor"}
    for name in joint_names()[1:]:
        roles[name] = "elevator_landing_door" if name.startswith("landing_") else (
            "elevator_cab_door" if "_door_" in name else "elevator_cab_enclosure"
        )
    lift_stiffness = max(180.0, masses["elevator_lift"] * 9.81 / 0.05)
    lift_tree_mass = sum(
        mass for name, mass in masses.items()
        if name == "elevator_lift" or name.startswith("lift_cab_")
    )
    # Directly connected joint bodies already ignore each other. The cab's
    # separately jointed sibling panels and doors must ignore one another too,
    # while retaining collisions with riders, other assemblies, and the world.
    assembly_system = f"c12_elevator_{size}_assembly"
    return {
        "mass_kg": masses,
        "roles": roles,
        "joint_drives": {"elevator_lift": {
            # Damping ratio 1.5 for the whole moving cab tree, not just its floor.
            "damping": round(3.0 * math.sqrt(lift_stiffness * lift_tree_mass), 2),
        }},
        "collision_filters": [{
            "collisionSystems": [assembly_system],
            "notCollideWithSystems": [assembly_system],
        }],
        "collider_filter": 0,
        "node_extras": {
            "elevator_lift": {
                "controller": "elevatorController",
                "jointCoordinatesM": [0, 3, 6],
                "storeyHeightsM": [0, 3, 6],
                "axis": "vertical",
                "cabFloorThicknessM": 0.1,
            }
        },
        "scene_extras": {
            "c12Elevator": {
                "schema": 1,
                "shaftWidthM": size / 1000,
                "shaftDepthM": size / 1000,
                "storeysM": [0, 3, 6],
                "liftJoint": "elevator_lift",
                "liftLimitsM": [0, 6],
                "openingWidthM": opening / 1000,
                "cabWidthM": cab / 1000,
                "cabDoorJoints": ["lift_cab_door_left_slide", "lift_cab_door_right_slide"],
                "landingDoorJoints": [
                    [f"landing_{floor}_door_{side}_slide" for side in ("left", "right")]
                    for floor in range(3)
                ],
                "callControls": ["call_floor_0", "call_floor_1", "call_floor_2"],
                "floorControls": ["cab_floor_0", "cab_floor_1", "cab_floor_2"],
                "enclosureLockTravelM": LOCK_TRAVEL_MM / 1000,
            }
        },
    }


def _door_pair(prefix, floor_z, opening, y, parent, cab=False):
    leaf_w = opening / 2
    leaf_h = CAB_DOOR_HEIGHT
    parts = []
    for side, sign, axis in (("left", -1, "-X"), ("right", 1, "X")):
        # A framed glass leaf, grouped as one body; its collider follows only the leaf.
        cx = sign * opening / 4
        glass = _box(
            f"{prefix}_{side}_glass",
            leaf_w - 90,
            42,
            leaf_h - 140,
            x=cx,
            y=y,
            z=floor_z + 70,
            material=CAB_GLASS if cab else GLASS,
            opacity=0.38,
        )
        stile = _box(
            f"{prefix}_{side}_stile",
            70,
            58,
            leaf_h,
            x=sign * 35,
            y=y,
            z=floor_z,
            material=DARK_STEEL,
        )
        rail = _box(
            f"{prefix}_{side}_rail",
            leaf_w,
            58,
            70,
            x=cx,
            y=y,
            z=floor_z,
            material=DARK_STEEL,
        )
        leaf = s3d.group(f"{prefix}_{side}", glass, stile, rail)
        joint = f"{prefix}_{side}_slide"
        _slide(joint, leaf, parent, axis, leaf_w)
        parts.append(leaf)
    return parts


def build_elevator(size, name):
    if size not in (3000, 6000):
        raise ValueError("C12 elevator size must be 3000 or 6000 mm")
    opening = 1200 if size == 3000 else 2400
    cab = size - 500
    half = size / 2
    cab_half = cab / 2
    statics = []

    statics.append(_box("shaft_base", size, size, 100, material=DARK_STEEL))
    statics.append(_box("shaft_crown", size, size, 100, z=SHAFT_HEIGHT - 100, material=DARK_STEEL))

    for sx in (-1, 1):
        for sy in (-1, 1):
            statics.append(_box(
                f"shaft_post_{'l' if sx < 0 else 'r'}_{'front' if sy < 0 else 'back'}",
                120, 120, SHAFT_HEIGHT,
                x=sx * (half - 60), y=sy * (half - 60), material=STEEL,
            ))

    guide_l = _box("guide_rail_left", 90, 120, 8800,
                   x=-(cab_half - 90), y=half - 180, z=100, material=DARK_STEEL)
    guide_r = _box("guide_rail_right", 90, 120, 8800,
                   x=cab_half - 90, y=half - 180, z=100, material=DARK_STEEL)
    statics += [guide_l, guide_r]

    statics.append(_box("shaft_glass_back", size - 300, 60, 8700,
                        y=half - 90, z=200, material=GLASS, opacity=0.34))
    for side, sx in (("left", -1), ("right", 1)):
        statics.append(_box(f"shaft_glass_{side}", 60, size - 300, 8700,
                            x=sx * (half - 90), z=200, material=GLASS, opacity=0.34))

    landing_parents = []
    for floor, storey in enumerate(STOREYS_MM):
        sill = _box(f"landing_{floor}_sill", size, 200, 100,
                    y=-half + 100, z=storey + 100, material=DARK_STEEL)
        statics.append(sill)
        side_w = (size - opening) / 2
        panel_l = _box(f"landing_{floor}_panel_left", side_w, 60, CAB_ENCLOSURE_HEIGHT,
                       x=-(opening / 2 + side_w / 2), y=-half + 190, z=storey + 200,
                       material=GLASS, opacity=0.42)
        panel_r = _box(f"landing_{floor}_panel_right", side_w, 60, CAB_ENCLOSURE_HEIGHT,
                       x=opening / 2 + side_w / 2, y=-half + 190, z=storey + 200,
                       material=GLASS, opacity=0.42)
        lintel = _box(f"landing_{floor}_lintel", opening, 100, 300,
                      y=-half + 150, z=storey + 200 + CAB_DOOR_HEIGHT, material=STEEL)
        transom_h = 500 if floor < 2 else 300
        transom = _box(f"landing_{floor}_transom", size - 240, 60, transom_h,
                       y=-half + 90, z=storey + 2700, material=GLASS, opacity=0.34)
        statics += [panel_l, panel_r, lintel, transom]
        statics += _door_pair(
            f"landing_{floor}_door", storey + 200, opening, -half + 100, panel_l,
        )
        statics.append(_box(f"call_floor_{floor}", 90, 45, 150,
                            x=opening / 2 + 150, y=-half + 90, z=storey + 1150,
                            material=CONTROL, emission=0.8))
        landing_parents.append(panel_l)

    # The driven cab floor is the parent of the enclosure locks and cab doors.
    cab_floor = _box("cab_floor", cab, cab, 100, z=100, material=DARK_STEEL)
    s3d.joint("elevator_lift", cab_floor, on=s3d.bbox(guide_l, "-Z"),
              kind="prismatic", axis="Z", range=(0, 6000))

    enclosure = []
    enclosure.append(_lock("lift_cab_back_lock", _box(
        "cab_back_glass", cab - 120, 60, 2300, y=cab_half - 60, z=200,
        material=CAB_GLASS, opacity=0.36,
    ), cab_floor))
    enclosure.append(_lock("lift_cab_left_lock", _box(
        "cab_left_glass", 60, cab - 120, 2300, x=-cab_half + 60, z=200,
        material=CAB_GLASS, opacity=0.36,
    ), cab_floor))
    right_wall = _box("cab_right_glass", 60, cab - 120, 2300,
                      x=cab_half - 60, z=200, material=CAB_GLASS, opacity=0.36)
    # Three physical floor buttons travel with the right enclosure body.
    buttons = []
    for floor in range(3):
        buttons.append(_box(f"cab_floor_{floor}", 35, 90, 90,
                            x=cab_half - 95, y=-cab_half + 300, z=1050 + floor * 160,
                            material=CONTROL, emission=0.8))
    right_wall = s3d.group("cab_right_wall", right_wall, *buttons)
    enclosure.append(_lock("lift_cab_right_lock", right_wall, cab_floor))
    enclosure.append(_lock("lift_cab_roof_lock", _box(
        "cab_roof", cab, cab, 100, z=2400, material=STEEL,
    ), cab_floor))

    front_side = (cab - opening) / 2
    enclosure.append(_lock("lift_cab_front_left_lock", _box(
        "cab_front_left", front_side, 60, CAB_ENCLOSURE_HEIGHT,
        x=-(opening / 2 + front_side / 2), y=-cab_half + 170, z=200,
        material=CAB_GLASS, opacity=0.40,
    ), cab_floor))
    enclosure.append(_lock("lift_cab_front_right_lock", _box(
        "cab_front_right", front_side, 60, CAB_ENCLOSURE_HEIGHT,
        x=opening / 2 + front_side / 2, y=-cab_half + 170, z=200,
        material=CAB_GLASS, opacity=0.40,
    ), cab_floor))
    cab_doors = _door_pair("lift_cab_door", 200, opening, -cab_half + 80, cab_floor, cab=True)

    return s3d.assembly(name, *statics, cab_floor, *enclosure, *cab_doors)
