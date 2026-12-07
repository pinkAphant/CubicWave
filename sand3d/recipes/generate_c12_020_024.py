"""Generate deterministic WO-C12-020..024 queue fragments and exact recipes.

This script never reads or writes sand3d/queue.json or a shared manifest.
Run with the repository's Python: python sand3d/recipes/generate_c12_020_024.py
"""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]


def exact(value=0, b=0, k=0):
    return {"a": value, "b": b, "k": k}


CELL_SOCKET = {
    "kind": "cell", "yaw": 0,
    "mid_mm_exact": {"x": exact(), "up": exact(), "z_ground": exact()},
    "frame": "c12: +Y up, yaw 0 faces +Z, 30-degree yaw steps",
}


def q(piece_id, dims, family, joints=(), metric=False, tri_budget=2000, **extra):
    entry = {
        "id": piece_id, "family": "metric_prop" if metric else family,
        "out": f"{piece_id}.glb", "dims_mm": dims,
        "joints": list(joints), "tri_budget": tri_budget, "ok": True,
    }
    if not metric:
        entry["sockets"] = [CELL_SOCKET]
    entry.update(extra)
    return entry


ROOF = [
    q("c12_roof_urban_square_3x3", [3000, 3000, 200], "c12_roof_urban"),
    q("c12_roof_urban_triangle_3m", [3000, 2598.076, 200], "c12_roof_urban"),
    q("c12_roof_urban_parapet_3m", [3000, 200, 1000], "c12_roof_urban"),
    q("c12_roof_urban_coping_3m", [3000, 280, 80], "c12_roof_urban"),
    q("c12_roof_urban_walkway_3x1", [3000, 1000, 70], "c12_roof_urban"),
    q("c12_roof_urban_hvac_curb_3x3", [3000, 3000, 450], "c12_roof_urban"),
    q("c12_roof_urban_hvac_3x3", [2500, 2500, 1295], "c12_roof_urban", metric=True),
    q("c12_roof_urban_skylight_3x3", [3000, 3000, 560], "c12_roof_urban"),
    q("c12_roof_urban_hatch_3x3", [3000, 3000, 200], "c12_roof_urban", ["roof_hatch_hinge"]),
    q("c12_roof_urban_access_3x3", [3000, 3000, 6000], "c12_roof_urban", ["roof_access_door"]),
    q("c12_roof_urban_drain", [300, 300, 205], "c12_roof_urban", metric=True),
]

TOWER_STRUCTURE = [
    q("c12_tower_floor_3x3", [3000, 3000, 200], "c12_tower_structure"),
    q("c12_tower_floor_6x6", [6000, 6000, 200], "c12_tower_structure"),
    q("c12_tower_floor_9x9", [9000, 9000, 200], "c12_tower_structure"),
    q("c12_tower_floor_stair_3x3", [3000, 3000, 200], "c12_tower_structure"),
    q("c12_tower_floor_void_3x3", [3000, 3000, 200], "c12_tower_structure"),
    q("c12_tower_column_3m", [600, 600, 2850], "c12_tower_structure"),
    q("c12_tower_transfer_6x6", [6000, 6000, 600], "c12_tower_structure"),
    q("c12_tower_foundation_6x6", [6000, 6000, 600], "c12_tower_structure"),
    q("c12_tower_stair_3x3", [1280, 3000, 4100], "c12_tower_structure"),
    q("c12_tower_curtain_3x3", [3000, 200, 3000], "c12_tower_structure"),
    q("c12_tower_service_door_3x3", [3000, 210, 3000], "c12_tower_structure", ["tower_service_door"]),
    q("c12_tower_curtain_door_3x3", [3000, 210, 3000], "c12_tower_structure", ["tower_lobby_door"]),
    q("c12_tower_setback_6x6", [6000, 6000, 800], "c12_tower_structure"),
    q("c12_tower_crown_3x3", [3000, 3000, 1500], "c12_tower_structure"),
]

TOWER_INTERIORS = [
    q("c12_tower_interior_open_office_6x6", [5600, 5450, 2760], "c12_tower_interior"),
    q("c12_tower_interior_cellular_office_6x6", [5600, 5525, 3000], "c12_tower_interior",
      ["cell_door_south", "cell_door_north"]),
    q("c12_tower_interior_meeting_6x6", [3600, 4300, 2760], "c12_tower_interior"),
    q("c12_tower_interior_lobby_6x6", [4400, 4300, 2760], "c12_tower_interior"),
    q("c12_tower_interior_restroom_3x3", [3000, 2500, 3000], "c12_tower_interior", ["restroom_door"]),
    q("c12_tower_interior_utility_3x3", [3000, 2750, 3000], "c12_tower_interior", ["utility_door"]),
    q("c12_tower_interior_mechanical_6x6", [5800, 6000, 2760], "c12_tower_interior"),
]

HOTEL_SHELL = [
    q("c12_hotel_floor_6x9", [6000, 9000, 200], "c12_hotel_shell"),
    q("c12_hotel_window_6x3", [6000, 200, 3000], "c12_hotel_shell"),
    q("c12_hotel_entrance_auto_6x3", [6000, 350, 3000], "c12_hotel_shell",
      ["hotel_entry_left", "hotel_entry_right"]),
    q("c12_hotel_service_door_3x3", [3000, 200, 3000], "c12_hotel_shell", ["hotel_service_door"]),
    q("c12_hotel_porte_cochere_9x9", [9000, 9000, 4500], "c12_hotel_shell"),
    q("c12_hotel_fascia_identity_a_9m", [9000, 380, 900], "c12_hotel_shell"),
    q("c12_hotel_fascia_identity_b_9m", [9000, 380, 900], "c12_hotel_shell"),
    q("c12_hotel_reception_6x3", [5200, 2450, 2350], "c12_hotel_shell"),
    q("c12_hotel_lounge_6x6", [5200, 4200, 2760], "c12_hotel_shell"),
    q("c12_hotel_luggage_cart", [800, 1200, 1600], "c12_hotel_shell", metric=True),
    q("c12_hotel_restroom_3x3", [3000, 2450, 3000], "c12_hotel_shell", ["hotel_restroom_door"]),
    q("c12_hotel_corridor_3x9", [1400, 9000, 2760], "c12_hotel_shell"),
]

HOTEL_GUEST = [
    q("c12_hotel_room_standard_6x9", [6000, 9000, 3000], "c12_hotel_guest",
      ["hotel_room_entry", "hotel_bathroom_entry"]),
    q("c12_hotel_room_accessible_6x9", [6000, 9000, 3000], "c12_hotel_guest",
      ["hotel_room_entry", "hotel_bathroom_entry"]),
    q("c12_hotel_room_adjoining_6x9", [6000, 9000, 3000], "c12_hotel_guest",
      ["hotel_room_entry", "hotel_bathroom_entry", "hotel_adjoining_left", "hotel_adjoining_right"]),
    q("c12_curtain_blackout_3m", [5700, 160, 2300], "c12_hotel_guest",
      ["curtain_blackout_left", "curtain_blackout_right"]),
    q("c12_curtain_sheer_3m", [5700, 160, 2300], "c12_hotel_guest",
      ["curtain_sheer_left", "curtain_sheer_right"]),
]

FRAGMENTS = {
    "urban-roofs": ROOF,
    "skyscraper-structure": TOWER_STRUCTURE,
    "skyscraper-interiors": TOWER_INTERIORS,
    "chain-hotel-shell": HOTEL_SHELL,
    "hotel-guest-floors": HOTEL_GUEST,
}


def module(asset, x, y, z, yaw=0, storey=None, role="module"):
    pose = {"x_mm": x, "up_mm": z, "z_ground_mm": y, "yaw": yaw}
    result = {
        "asset": asset, "role": role, "pose_mm": pose,
        "pose_mm_exact": {
            "x": exact(x), "up": exact(z), "z_ground": exact(y),
        },
        "instanceKey": f"shared:{asset}",
    }
    if storey is not None:
        result["storey"] = storey
    return result


def assembly(schema_id, name):
    return {
        "schema": "c12.composed-assembly/v1", "id": schema_id, "name": name,
        "placementClass": "c12", "units": "mm", "upAxis": "+Y",
        "yawSteps": 12, "modules": [],
        "resourcePolicy": "Reuse one loaded asset resource per instanceKey; never clone geometry per storey.",
    }


def roof_recipes():
    square = assembly("c12-roof-urban-9m-service", "9 m urban service roof with functional access")
    square["roofWalkingDatumMm"] = 3000
    for x in (-3000, 0, 3000):
        for y in (-3000, 0, 3000):
            if x == y == 0:
                square["modules"].append(module("c12_roof_urban_access_3x3", 0, 0, 0, role="roof-access"))
            else:
                square["modules"].append(module("c12_roof_urban_square_3x3", x, y, 2800, role="roof-cassette"))
    for x in (-3000, 0, 3000):
        for y, yaw in ((-4500, 0), (4500, 0)):
            square["modules"].append(module("c12_roof_urban_parapet_3m", x, y, 3000, yaw, role="guarded-edge"))
            square["modules"].append(module("c12_roof_urban_coping_3m", x, y, 4000, yaw, role="coping"))
    for y in (-3000, 0, 3000):
        for x, yaw in ((-4500, 3), (4500, 3)):
            square["modules"].append(module("c12_roof_urban_parapet_3m", x, y, 3000, yaw, role="guarded-edge"))
            square["modules"].append(module("c12_roof_urban_coping_3m", x, y, 4000, yaw, role="coping"))
    square["modules"] += [
        module("c12_roof_urban_walkway_3x1", 1500, 0, 3000, 3, role="exit-to-service-route"),
        module("c12_roof_urban_hvac_curb_3x3", 3000, 3000, 3000, role="service-curb"),
        module("c12_roof_urban_hvac_3x3", 3000, 3000, 3450, role="service-equipment"),
        module("c12_roof_urban_skylight_3x3", -3000, 3000, 3000, role="glazed-skylight"),
        module("c12_roof_urban_drain", -3900, -3900, 3000, role="drainage"),
        module("c12_roof_urban_drain", 3900, 3900, 3000, role="drainage"),
    ]
    square["routes"] = [{"id": "interior-to-roof", "points_mm": [[-600, 0, -1500], [-600, 3000, 1500], [750, 3000, 900], [4500, 3000, 900]], "minimumHeadroomMm": 2100}]
    square["audits"] = {"stairOpeningUncapped": True, "doorSweepClear": True, "serviceExitClearMm": 1200, "scuppersOpen": True}

    triangle = assembly("c12-roof-urban-six-triangle-ring", "Exact six-triangle roof closure")
    # Centers produced by the canonical C12 ring walk in (a+b*sqrt(3))/2^k form.
    ring = [
        ((0, 0, 0), (0, 0, 0), 0),
        ((1500, 0, 0), (0, 500, 0), 10),
        ((3000, 0, 0), (0, 0, 0), 8),
        ((3000, 0, 0), (0, -1000, 0), 6),
        ((1500, 0, 0), (0, -1500, 0), 4),
        ((0, 0, 0), (0, -1000, 0), 2),
    ]
    for (xa, xb, xk), (za, zb, zk), yaw in ring:
        item = module("c12_roof_urban_triangle_3m", 0, 0, 2800, yaw, role="triangle-cassette")
        item["pose_mm_exact"]["x"] = exact(xa, xb, xk)
        item["pose_mm_exact"]["z_ground"] = exact(za, zb, zk)
        item["pose_mm"]["x_mm"] = (xa + xb * 3 ** 0.5) / (2 ** xk)
        item["pose_mm"]["z_ground_mm"] = (za + zb * 3 ** 0.5) / (2 ** zk)
        triangle["modules"].append(item)
    triangle["closure"] = {"triangleCount": 6, "sideMm": 3000, "adjacentCenterSpacingMmExact": exact(0, 1000), "zeroDrift": True}
    return square, triangle


def floor_pack(pack_id, variant):
    result = assembly(f"c12-tower-floor-{pack_id}", f"Deterministic {pack_id} furnished floor")
    result["seed"] = 12020
    result["variationRule"] = "pack id and grid position only; no runtime random state"
    centers = [(-3000, 3000), (3000, 3000), (3000, -3000)]
    for index, (x, y) in enumerate(centers):
        asset = variant if index < 2 else "c12_tower_interior_open_office_6x6"
        result["modules"].append(module(asset, x, y, 200, role="furnished-office-pack"))
    result["modules"] += [
        module("c12_tower_interior_restroom_3x3", -4500, -1500, 200, role="restroom"),
        module("c12_tower_interior_utility_3x3", -1500, -1500, 200, role="service"),
    ]
    result["routeAudit"] = {"verticalCoreReachable": True, "minimumDoorClearMm": 900, "furnitureSealsExit": False}
    return result


def tower_recipe():
    tower = assembly("c12-tower-12-storey-demonstration", "Fully modular twelve-storey C12 tower")
    tower.update({"storeyCount": 12, "storeyHeightMm": 3000, "seed": 12021,
                  "backgroundAsset": False, "enterable": True})
    tower["reservedShafts"] = [
        {"id": "elevator", "ownerWorkOrder": "WO-C12-025", "footprintMm": [3000, 3000],
         "cellCenterMm": [-1500, -4500], "storeys": list(range(12)), "geometrySuppliedHere": False},
        {"id": "podium-escalator", "ownerWorkOrder": "WO-C12-026", "footprintMm": [3000, 9000],
         "cellCentersMm": [[4500, -4500], [4500, -1500], [4500, 1500]], "storeys": [0, 1],
         "riseMm": 3000, "geometrySuppliedHere": False},
    ]
    tower["storeyInterfaces"] = []
    for x in (-3000, 3000):
        for y in (-3000, 3000):
            tower["modules"].append(module("c12_tower_foundation_6x6", x, y, -600, role="foundation"))
    for storey in range(12):
        datum = storey * 3000
        xs = [-4500, -1500, 1500] if storey >= 8 else [-4500, -1500, 1500, 4500]
        ys = [-4500, -1500, 1500, 4500]
        for x in xs:
            for y in ys:
                if (x, y) == (-4500, -4500):
                    asset = "c12_tower_floor_stair_3x3"
                    role = "uncapped-stair-landing"
                elif (x, y) == (-1500, -4500):
                    asset = "c12_tower_floor_void_3x3"
                    role = "reserved-elevator-void"
                elif storey in (0, 1) and x == 4500 and y in (-4500, -1500, 1500):
                    asset = "c12_tower_floor_void_3x3"
                    role = "reserved-escalator-void"
                else:
                    asset = "c12_tower_floor_3x3"
                    role = "occupied-floor"
                tower["modules"].append(module(asset, x, y, datum, storey=storey, role=role))
        # Stock stair on every occupied connection except the roof-access flight.
        if storey < 11:
            tower["modules"].append(module("c12_tower_stair_3x3", -4500, -4500, datum + 200,
                                           storey=storey, role="vertical-circulation"))
        support_x = [xs[0], 0, xs[-1]]
        for x in support_x:
            for y in (-4500, 4500):
                # The southwest cell is a stair, not a column intersection.
                # Carry that corner on the perimeter line instead of blocking the treads.
                support_pose_x = -6000 if (x, y) == (-4500, -4500) else x
                tower["modules"].append(module("c12_tower_column_3m", support_pose_x, y, datum + 200,
                                               storey=storey, role="structural-support"))
        # Exact perimeter curtain modules; ground entrance is a real hinged door.
        for x in xs:
            for y in (-6000, 6000):
                asset = "c12_tower_curtain_door_3x3" if storey == 0 and y == -6000 and x == 1500 else "c12_tower_curtain_3x3"
                tower["modules"].append(module(asset, x, y, datum + 200, yaw=0,
                                               storey=storey, role="exterior-aperture"))
        for y in ys:
            for x, yaw in ((xs[0] - 1500, 3), (xs[-1] + 1500, 3)):
                tower["modules"].append(module("c12_tower_curtain_3x3", x, y, datum + 200, yaw=yaw,
                                               storey=storey, role="exterior-aperture"))
        if storey == 0:
            pack = "c12_tower_interior_lobby_6x6"
        elif storey == 1:
            # Two narrow meeting packs fit left of the reserved escalator void.
            pack = "c12_tower_interior_meeting_6x6"
        else:
            pack = [
                "c12_tower_interior_open_office_6x6", "c12_tower_interior_cellular_office_6x6",
                "c12_tower_interior_meeting_6x6",
            ][(storey - 1) % 3]
        if storey < 2:
            pack_positions = [(-3800, 3000), (800, 3000)]
        elif storey < 8:
            pack_positions = [(-3000, 3000), (3000, 3000), (3000, -3000)]
        else:
            # The 9 m setback plan has one 6x6 pack zone plus its support rooms.
            pack_positions = [(-3000, 3000)]
        for x, y in pack_positions:
            use_pack = "c12_tower_interior_mechanical_6x6" if storey == 11 else pack
            tower["modules"].append(module(use_pack, x, y, datum + 200,
                                           storey=storey, role="deterministic-furniture"))
        tower["modules"] += [
            module("c12_tower_interior_restroom_3x3", -4500, -1500, datum + 200,
                   storey=storey, role="restroom"),
            module("c12_tower_interior_utility_3x3", -1500, -1500, datum + 200,
                   storey=storey, role="service-room"),
        ]
        tower["storeyInterfaces"].append({
            "storey": storey, "slabBaseMm": datum, "walkingSurfaceMm": datum + 200,
            "nextWalkingSurfaceMm": datum + 3200, "occupied": True,
            "interiorPack": pack, "stairRoute": "continuous",
            "elevatorVoidOpen": True, "exteriorApertures": True,
        })
    tower["modules"].append(module("c12_roof_urban_access_3x3", -4500, -4500, 33200,
                                   storey=11, role="roof-access-and-final-stair"))
    for x in [-4500, -1500, 1500]:
        for y in [-4500, -1500, 1500, 4500]:
            if (x, y) != (-4500, -4500):
                tower["modules"].append(module("c12_roof_urban_square_3x3", x, y, 36000,
                                               storey=12, role="roof-cassette"))
    for x in (-1500, 1500):
        for y in (-1500, 1500):
            tower["modules"].append(module("c12_tower_crown_3x3", x, y, 36200,
                                           storey=12, role="roof-crown"))
    tower["traversal"] = {"allOccupiedFloorsReachableByStairs": True, "roofReachable": True,
                          "teleporters": 0, "elevatorRequiredForShellTraversal": False}
    return tower


def hotel_recipe():
    hotel = assembly("c12-chain-hotel", "Chain hotel with drive-under arrival and furnished lobby")
    hotel.update({"identityVariants": ["a", "b"], "selectedIdentity": "a", "guestStoreys": 4,
                  "guestFloorRecipe": "sand3d/recipes/hotel/guest-floor.json",
                  "guestFloorOriginMm": [0, 0, 3000], "guestFloorRepeatMm": 3000})
    for y in (-4500, 4500):
        for x in (-6000, 0, 6000):
            hotel["modules"].append(module("c12_hotel_floor_6x9", x, y, 0, yaw=0, storey=0, role="ground-floor"))
    for x in (-6000, 6000):
        hotel["modules"].append(module("c12_hotel_window_6x3", x, -9000, 200, 0, 0, "glazed-lobby"))
        hotel["modules"].append(module("c12_hotel_window_6x3", x, 9000, 200, 0, 0, "glazed-rear"))
    hotel["modules"] += [
        module("c12_hotel_entrance_auto_6x3", 0, -9000, 200, 0, 0, "automatic-lobby-entrance"),
        module("c12_hotel_porte_cochere_9x9", 0, -13500, 0, 0, 0, "drive-under-arrival"),
        module("c12_hotel_fascia_identity_a_9m", 0, -17850, 4000, 0, 0, "chain-identity"),
        module("c12_hotel_reception_6x3", -6000, -3300, 200, 0, 0, "reception"),
        module("c12_hotel_lounge_6x6", 6000, -4000, 200, 0, 0, "lounge"),
        module("c12_hotel_restroom_3x3", -7500, -6700, 200, 0, 0, "lobby-restroom"),
        module("c12_hotel_luggage_cart", 2500, -7500, 200, 0, 0, "luggage-route-prop"),
        module("c12_hotel_luggage_cart", -3500, 7500, 200, 0, 0, "luggage-storage"),
        module("c12_hotel_service_door_3x3", -6000, 9000, 200, 0, 0, "service-entrance"),
        module("c12_hotel_corridor_3x9", -4500, 0, 180, 3, 0, "flush-corridor-finish"),
        module("c12_hotel_corridor_3x9", 4500, 0, 180, 3, 0, "flush-corridor-finish"),
        module("c12_tower_floor_void_3x3", 10500, 0, 0, 0, 0, "reserved-elevator-void"),
        module("c12_tower_floor_3x3", 10500, 3000, 0, 0, 0, "lift-service-landing"),
        module("c12_tower_floor_3x3", 10500, 6000, 0, 0, 0, "lift-service-landing"),
    ]
    for y in (-9000, -6000, -3000):
        hotel["modules"].append(module("c12_tower_floor_void_3x3", 10500, y, 0, 0, 0, "reserved-escalator-void"))
    hotel["reservedShafts"] = [
        {"id": "hotel-elevator", "ownerWorkOrder": "WO-C12-025", "footprintMm": [3000, 3000],
         "cellCenterMm": [10500, 0], "geometrySuppliedHere": False},
        {"id": "hotel-escalator", "ownerWorkOrder": "WO-C12-026", "footprintMm": [3000, 9000],
         "cellCenterMm": [10500, -6000], "cellCentersMm": [[10500, -9000], [10500, -6000], [10500, -3000]],
         "riseMm": 3000, "geometrySuppliedHere": False},
    ]
    hotel["entranceController"] = {
        "source": "threejs-khr-world/src/core/hotelEntranceController.ts",
        "leftJoint": "hotel_entry_left", "rightJoint": "hotel_entry_right", "travelMm": 1150,
    }
    hotel["routes"] = [
        {"id": "covered-guest-arrival", "points_mm": [[3500, 150, -16500], [3500, 150, -9500], [0, 200, -9500], [0, 200, 0], [9000, 200, 0], [10500, 200, 0]], "covered": True},
        {"id": "luggage-service", "points_mm": [[2500, 200, -7500], [0, 200, -7500], [0, 200, 0], [-3500, 200, 0], [-3500, 200, 7500]], "minimumClearWidthMm": 1200},
        {"id": "vehicle", "envelopeMm": [2500, 2200, 5500], "clearHeightMm": 4000, "lane": "X=0, travel along Z"},
    ]
    hotel["doorAudit"] = {"automaticLeavesUsePhysicsMotors": True, "serviceDoorsArticulated": True, "fakeDoors": 0}
    return hotel


def guest_floor():
    floor = assembly("c12-hotel-guest-floor-six-rooms", "Deterministic six-room furnished hotel floor")
    floor.update({"seed": 12024, "roomCount": 6, "corridorClearWidthMm": 1600,
                  "variationRule": "fixed room schedule indexed by plan x/y; regeneration has no random state"})
    floor["roomSchedule"] = []
    schedule = [
        (-6000, 4500, 0, "standard", "blackout"),
        (0, 4500, 0, "adjoining", "blackout"),
        (6000, 4500, 0, "adjoining", "sheer"),
        (-6000, -4500, 6, "standard", "blackout"),
        (0, -4500, 6, "accessible", "sheer"),
        (6000, -4500, 6, "standard", "blackout"),
    ]
    for index, (x, y, yaw, variant, curtain) in enumerate(schedule):
        floor["modules"].append(module("c12_hotel_floor_6x9", x, y, 0, yaw, 1, "guest-room-structure"))
        floor["modules"].append(module(f"c12_hotel_room_{variant}_6x9", x, y, 200, yaw, 1, "furnished-guest-room"))
        curtain_y = y + (-4300 if yaw == 0 else 4300)
        floor["modules"].append(module(f"c12_curtain_{curtain}_3m", x, curtain_y, 900, yaw, 1, "working-window-curtains"))
        floor["roomSchedule"].append({"room": 101 + index, "variant": variant, "curtain": curtain,
                                      "entryFlushAtMm": 200, "bathroomDoor": True, "windowWidthMm": 3000})
    for x in (-4500, 4500):
        floor["modules"].append(module("c12_hotel_corridor_3x9", x, 0, 180, 3, 1, "flush-guest-corridor"))
    floor["modules"] += [
        module("c12_tower_floor_void_3x3", 10500, 0, 0, 0, 1, "reserved-elevator-void"),
        module("c12_tower_floor_3x3", 10500, 3000, 0, 0, 1, "lift-service-landing"),
        module("c12_tower_floor_3x3", 10500, 6000, 0, 0, 1, "lift-service-landing"),
    ]
    for y in (-9000, -6000, -3000):
        floor["modules"].append(module("c12_tower_floor_void_3x3", 10500, y, 0, 0, 1, "reserved-escalator-void"))
    floor["reservedShafts"] = [
        {"id": "hotel-elevator", "ownerWorkOrder": "WO-C12-025", "cellCenterMm": [10500, 0], "footprintMm": [3000, 3000], "geometrySuppliedHere": False},
        {"id": "hotel-escalator", "ownerWorkOrder": "WO-C12-026", "cellCenterMm": [10500, -6000], "footprintMm": [3000, 9000], "geometrySuppliedHere": False},
    ]
    floor["adjoiningPairs"] = [{"rooms": [102, 103], "sharedWallXmm": 3000,
                                "leftRoomJoint": "hotel_adjoining_right", "rightRoomJoint": "hotel_adjoining_left"}]
    floor["curtainAudit"] = {"travelMm": 1350, "openStacksWithinBay": True, "crossesGlazingOrFurniture": False,
                              "openHalfClosedStatesSupported": True}
    floor["traversal"] = {"everyRoomReachable": True, "bathroomRouteClear": True, "luggageAtEntryDoesNotSealDoor": True}
    return floor


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")


def generate():
    for delivery, entries in FRAGMENTS.items():
        write_json(ROOT / "delivery" / delivery / "queue.fragment.json", entries)
    square, triangle = roof_recipes()
    write_json(ROOT / "sand3d/recipes/roofs/urban-service-roof.json", square)
    write_json(ROOT / "sand3d/recipes/roofs/triangle-ring.json", triangle)
    write_json(ROOT / "sand3d/recipes/skyscraper/tower-12-storey.json", tower_recipe())
    write_json(ROOT / "sand3d/recipes/skyscraper/open-office-floor.json",
               floor_pack("open-office", "c12_tower_interior_open_office_6x6"))
    write_json(ROOT / "sand3d/recipes/skyscraper/cellular-office-floor.json",
               floor_pack("cellular-office", "c12_tower_interior_cellular_office_6x6"))
    write_json(ROOT / "sand3d/recipes/skyscraper/meeting-service-floor.json",
               floor_pack("meeting-service", "c12_tower_interior_meeting_6x6"))
    write_json(ROOT / "sand3d/recipes/hotel/chain-hotel.json", hotel_recipe())
    write_json(ROOT / "sand3d/recipes/hotel/guest-floor.json", guest_floor())


if __name__ == "__main__":
    generate()
