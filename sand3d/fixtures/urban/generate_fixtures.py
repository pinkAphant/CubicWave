"""Deterministically regenerate the WO-C12-010 JSON and tiny GLB fixtures."""
import copy
import json
import math
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent


def ex(a, b=0, k=0):
    return {"a": a, "b": b, "k": k}


def point(x, up, z):
    return {"x": x, "up": up, "z_ground": z}


def footprint(points):
    return [{"point_mm_exact": point(x, ex(0), z)} for x, z in points]


def socket(mid, kind="edge", yaw=0):
    return {"kind": kind, "yaw": yaw, "mid_mm_exact": mid}


def box(lo, hi):
    return {"min_mm_exact": point(*lo), "max_mm_exact": point(*hi)}


def pose(x=ex(0), up=ex(0), z=ex(0), yaw=0):
    return {"translation_mm_exact": point(x, up, z), "yaw": yaw}


def instance(ident, piece, placement=None, **kwargs):
    raw = {"id": ident, "piece": piece, "pose": pose(**kwargs)}
    if placement:
        raw["placement_class"] = placement
    return raw


def ref(ident, name):
    return {"instance": ident, "socket": name}


def room(ident, instances, storey="ground"):
    return {"id": ident, "storey": storey, "instances": instances}


def landing(room_id, instance_id, socket_name, aperture=None, room_socket=None):
    raw = {"room": room_id, "instance": instance_id, "socket": socket_name}
    if aperture:
        raw["aperture"] = aperture
    if room_socket:
        raw["room_socket"] = room_socket
    return raw


def base(ident, pieces=None):
    return {
        "schema": 1,
        "id": ident,
        "placement_class": "c12",
        "catalog": "catalog.json",
        "storeys": [{"id": "ground", "floor_up_mm_exact": ex(200)}],
        "instances": [],
        "connections": [],
        "rooms": [],
        "circulation_links": [],
        "expect": {"ok": True},
    }


def write_json(name, value):
    (HERE / name).write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")


def write_interface_glb(name, sockets, bad=False):
    binary = bytearray()
    views, accessors, meshes, nodes = [], [], [], []
    for index, (socket_name, declaration) in enumerate(sorted(sockets.items())):
        mid = declaration["mid_mm_exact"]
        values = [
            (mid[axis]["a"] + mid[axis]["b"] * math.sqrt(3.0)) / (1000.0 * (1 << mid[axis]["k"]))
            for axis in ("x", "up", "z_ground")
        ]
        if bad and socket_name == "east":
            values[0] += 0.0001  # 0.1 mm: above the declared 0.001 mm tolerance.
        offset = len(binary)
        binary += struct.pack("<fff", *values)
        views.append({"buffer": 0, "byteOffset": offset, "byteLength": 12})
        accessors.append({
            "bufferView": index, "componentType": 5126, "count": 1,
            "type": "VEC3", "min": values, "max": values,
        })
        meshes.append({"name": socket_name, "primitives": [{"attributes": {"POSITION": index}, "mode": 0}]})
        nodes.append({"name": socket_name, "mesh": index})
    doc = {
        "asset": {"version": "2.0", "generator": "WO-C12-010 deterministic fixture"},
        "scene": 0,
        "scenes": [{"nodes": list(range(len(nodes)))}],
        "nodes": nodes,
        "meshes": meshes,
        "accessors": accessors,
        "bufferViews": views,
        "buffers": [{"byteLength": len(binary)}],
    }
    encoded = json.dumps(doc, separators=(",", ":"), sort_keys=True).encode()
    encoded += b" " * ((-len(encoded)) % 4)
    binary += b"\0" * ((-len(binary)) % 4)
    total = 12 + 8 + len(encoded) + 8 + len(binary)
    output = struct.pack("<III", 0x46546C67, 2, total)
    output += struct.pack("<II", len(encoded), 0x4E4F534A) + encoded
    output += struct.pack("<II", len(binary), 0x004E4942) + binary
    (HERE / name).write_bytes(output)


def make_catalog():
    square = {
        "placement_class": "c12",
        "footprint_mm_exact": footprint([
            (ex(-1500), ex(-1500)), (ex(1500), ex(-1500)),
            (ex(1500), ex(1500)), (ex(-1500), ex(1500)),
        ]),
        "up_mm_exact": {"min": ex(0), "max": ex(200)},
        "sockets": {
            "east": socket(point(ex(1500), ex(200), ex(0)), yaw=9),
            "west": socket(point(ex(-1500), ex(200), ex(0)), yaw=3),
            "north": socket(point(ex(0), ex(200), ex(1500)), yaw=0),
            "south": socket(point(ex(0), ex(200), ex(-1500)), yaw=6),
            "top": socket(point(ex(0), ex(200), ex(0)), "top", 0),
        },
        "geometry": {
            "glb": "square_interfaces.glb", "units": "m", "tolerance_mm": 0.001,
            "interfaces": {name: {"node": name, "vertex_indices": [0]}
                           for name in ("east", "west", "north", "south", "top")},
        },
    }
    triangle = {
        "placement_class": "c12",
        "footprint_mm_exact": footprint([
            (ex(-1500), ex(0, -500)), (ex(1500), ex(0, -500)), (ex(0), ex(0, 1000)),
        ]),
        "up_mm_exact": {"min": ex(0), "max": ex(200)},
        "sockets": {
            "bottom": socket(point(ex(0), ex(200), ex(0, -500)), yaw=6),
            "right": socket(point(ex(750), ex(200), ex(0, 250)), yaw=10),
            "left": socket(point(ex(-750), ex(200), ex(0, 250)), yaw=2),
        },
    }
    rectangle = {
        "placement_class": "c12",
        "footprint_mm_exact": footprint([
            (ex(-1500), ex(-4500)), (ex(1500), ex(-4500)),
            (ex(1500), ex(4500)), (ex(-1500), ex(4500)),
        ]),
        "up_mm_exact": {"min": ex(0), "max": ex(200)},
        "sockets": {
            "north": socket(point(ex(0), ex(200), ex(4500)), yaw=0),
            "south": socket(point(ex(0), ex(200), ex(-4500)), yaw=6),
        },
    }
    ground = {
        "placement_class": "c12",
        "footprint_mm_exact": copy.deepcopy(square["footprint_mm_exact"]),
        "up_mm_exact": {"min": ex(0), "max": ex(3000)},
        "sockets": {
            "stack_top": socket(point(ex(0), ex(3000), ex(0)), "top", 0),
            "stair_bottom": socket(point(ex(1500), ex(0), ex(-1500)), "cell", 9),
            "elevator_bottom": socket(point(ex(-1500), ex(0), ex(0)), "cell", 3),
        },
    }
    upper = {
        "placement_class": "c12",
        "footprint_mm_exact": copy.deepcopy(square["footprint_mm_exact"]),
        "up_mm_exact": {"min": ex(0), "max": ex(200)},
        "sockets": {
            "stack_bottom": socket(point(ex(0), ex(0), ex(0)), "top", 0),
            "stair_top": socket(point(ex(1500), ex(0), ex(1500)), "cell", 9),
            "elevator_top": socket(point(ex(-1500), ex(0), ex(0)), "cell", 3),
        },
    }
    stair = {
        "placement_class": "c12",
        "footprint_mm_exact": footprint([
            (ex(-1500), ex(-3000)), (ex(1500), ex(-3000)),
            (ex(1500), ex(3000)), (ex(-1500), ex(3000)),
        ]),
        "up_mm_exact": {"min": ex(0), "max": ex(3000)},
        "sockets": {
            "bottom": socket(point(ex(-1500), ex(0), ex(-1500)), "cell", 9),
            "top": socket(point(ex(-1500), ex(3000), ex(1500)), "cell", 9),
        },
        "apertures": {
            "bottom_clear": box(
                (ex(-1600), ex(0), ex(-2000)), (ex(-1400), ex(2000), ex(-1000))),
            "top_clear": box(
                (ex(-1600), ex(3000), ex(1000)), (ex(-1400), ex(5000), ex(2000))),
        },
    }
    capped_stair = copy.deepcopy(stair)
    capped_stair["blockers"] = {
        "solid_cap": box((ex(-1600), ex(2900), ex(1000)), (ex(-1400), ex(3100), ex(2000))),
    }
    elevator = {
        "placement_class": "c12",
        "footprint_mm_exact": footprint([
            (ex(-1000), ex(-1000)), (ex(1000), ex(-1000)),
            (ex(1000), ex(1000)), (ex(-1000), ex(1000)),
        ]),
        "up_mm_exact": {"min": ex(0), "max": ex(3000)},
        "sockets": {
            "bottom": socket(point(ex(1000), ex(0), ex(0)), "cell", 9),
            "top": socket(point(ex(1000), ex(3000), ex(0)), "cell", 9),
        },
        "apertures": {
            "bottom_clear": box((ex(900), ex(0), ex(-500)), (ex(1100), ex(2000), ex(500))),
            "top_clear": box((ex(900), ex(3000), ex(-500)), (ex(1100), ex(5000), ex(500))),
        },
    }
    bad_elevator = copy.deepcopy(elevator)
    bad_elevator["sockets"]["top"] = socket(point(ex(1000), ex(2500), ex(0)), "cell", 9)
    door = {
        "placement_class": "c12",
        "footprint_mm_exact": footprint([
            (ex(-1500), ex(-100)), (ex(1500), ex(-100)),
            (ex(1500), ex(100)), (ex(-1500), ex(100)),
        ]),
        "up_mm_exact": {"min": ex(0), "max": ex(3000)},
        "sockets": {"door": socket(point(ex(0), ex(0), ex(0)), "edge", 0)},
        "apertures": {
            "walkthrough": box((ex(-450), ex(0), ex(-150)), (ex(450), ex(2100), ex(150))),
        },
        "joints": ["leaf_hinge"],
    }
    sealed_door = copy.deepcopy(door)
    sealed_door["blockers"] = {
        "sealed_panel": box((ex(-450), ex(0), ex(-50)), (ex(450), ex(2100), ex(50))),
    }
    off_lattice = copy.deepcopy(square)
    del off_lattice["geometry"]
    off_lattice["sockets"]["east"] = {
        "kind": "edge", "yaw": 9, "mid_mm": [1500.125, 200, 0],
    }
    bad_geometry = copy.deepcopy(square)
    bad_geometry["geometry"]["glb"] = "square_interfaces_bad.glb"
    hybrid_root = copy.deepcopy(square)
    del hybrid_root["geometry"]
    hybrid_root["sockets"]["northeast"] = socket(point(ex(1500), ex(200), ex(1500)), "cell", 0)
    water = {
        "placement_class": "c12-hybrid",
        "footprint_mm_exact": footprint([
            (ex(-1500), ex(-3000)), (ex(1500), ex(-3000)),
            (ex(1500), ex(3000)), (ex(-1500), ex(3000)),
        ]),
        "up_mm_exact": {"min": ex(0), "max": ex(200)},
        "sockets": {
            "shore": socket(point(ex(-1500), ex(200), ex(-3000)), "cell", 0),
            "free": socket(point(ex(0), ex(200), ex(3000)), "edge", 0),
        },
    }
    metric = {
        "placement_class": "metric",
        "footprint_mm": [[-500, -500], [500, -500], [500, 500], [-500, 500]],
        "up_mm": {"min": 0, "max": 1000},
        "sockets": {"mount": {"kind": "top", "mid_mm": [0, 1000, 0]}},
    }
    return {
        "schema": 1,
        "pieces": {
            "square": square, "triangle": triangle, "rectangle_3x9": rectangle,
            "vertical_ground": ground, "vertical_upper": upper,
            "stair": stair, "capped_stair": capped_stair,
            "elevator": elevator, "bad_elevator": bad_elevator,
            "door": door, "sealed_door": sealed_door,
            "off_lattice_square": off_lattice, "bad_geometry_square": bad_geometry,
            "hybrid_root": hybrid_root, "water_deck": water, "metric_prop": metric,
        },
    }


def pair_fixture(ident, piece, distance, a_socket, b_socket):
    doc = base(ident)
    doc["instances"] = [instance("a", piece), instance("b", piece, x=ex(distance))]
    doc["connections"] = [{"a": ref("a", a_socket), "b": ref("b", b_socket), "kind": "edge"}]
    doc["rooms"] = [room("room_a", ["a"]), room("room_b", ["b"])]
    doc["circulation_links"] = [{
        "kind": "walk",
        "landings": [landing("room_a", "a", a_socket), landing("room_b", "b", b_socket)],
    }]
    return doc


def vertical_fixture(ident, stair_piece="stair", elevator_piece="elevator"):
    doc = base(ident)
    doc["storeys"] = [
        {"id": "ground", "floor_up_mm_exact": ex(0)},
        {"id": "upper", "floor_up_mm_exact": ex(3000)},
    ]
    doc["instances"] = [
        instance("ground", "vertical_ground"),
        instance("upper", "vertical_upper", up=ex(3000)),
        instance("stair", stair_piece, x=ex(3000)),
        instance("elevator", elevator_piece, x=ex(-2500)),
    ]
    doc["connections"] = [{"a": ref("ground", "stack_top"), "b": ref("upper", "stack_bottom"), "kind": "stack"}]
    doc["rooms"] = [
        room("ground_room", ["ground", "stair", "elevator"], "ground"),
        room("upper_room", ["upper", "stair", "elevator"], "upper"),
    ]
    doc["circulation_links"] = [
        {
            "kind": "stair",
            "landings": [
                landing("ground_room", "stair", "bottom", "bottom_clear", ref("ground", "stair_bottom")),
                landing("upper_room", "stair", "top", "top_clear", ref("upper", "stair_top")),
            ],
        },
        {
            "kind": "elevator",
            "landings": [
                landing("ground_room", "elevator", "bottom", "bottom_clear", ref("ground", "elevator_bottom")),
                landing("upper_room", "elevator", "top", "top_clear", ref("upper", "elevator_top")),
            ],
        },
    ]
    return doc


def door_fixture(ident, piece="door"):
    doc = base(ident)
    doc["storeys"] = [{"id": "ground", "floor_up_mm_exact": ex(0)}]
    doc["instances"] = [{"id": "door", "piece": piece, "pose": pose(), "functional_joints": ["leaf_hinge"]}]
    doc["rooms"] = [room("inside", ["door"]), room("outside", ["door"])]
    doc["circulation_links"] = [{
        "kind": "door", "joint": {"instance": "door", "name": "leaf_hinge"},
        "landings": [
            landing("inside", "door", "door", "walkthrough"),
            landing("outside", "door", "door", "walkthrough"),
        ],
    }]
    return doc


def hybrid_fixture(ident, declared=True):
    angle = math.radians(17)
    quaternion = [0.0, math.sin(angle / 2), 0.0, math.cos(angle / 2)]
    # Join only the northeast corner. Both local deck directions rotate into
    # the outside quadrant, so a 17-degree joint does not intersect the root.
    translation = [
        1500 + 1500 * math.cos(angle) + 3000 * math.sin(angle),
        0.0,
        1500 - 1500 * math.sin(angle) + 3000 * math.cos(angle),
    ]
    doc = base(ident)
    doc["placement_class"] = "c12-hybrid"
    doc["instances"] = [
        instance("shore", "hybrid_root"),
        {"id": "water", "piece": "water_deck", "pose": {
            "translation_mm": translation, "rotation_quat_xyzw": quaternion,
        }},
    ]
    connection = {"a": ref("shore", "northeast"), "b": ref("water", "shore"), "kind": "cell"}
    if declared:
        connection["boundary"] = "shore_to_water"
        doc["so3_boundaries"] = [{
            "name": "shore_to_water", "root": ref("shore", "northeast"),
            "outer": ref("water", "shore"), "tolerance_mm": 0.001,
        }]
    doc["connections"] = [connection]
    doc["rooms"] = []
    doc["circulation_links"] = []
    return doc


def main():
    catalog = make_catalog()
    write_json("catalog.json", catalog)
    write_interface_glb("square_interfaces.glb", catalog["pieces"]["square"]["sockets"])
    write_interface_glb("square_interfaces_bad.glb", catalog["pieces"]["square"]["sockets"], bad=True)

    write_json("valid_square.json", pair_fixture("valid_square", "square", 3000, "east", "west"))
    write_json("valid_rectangle_3x9.json", pair_fixture("valid_rectangle_3x9", "rectangle_3x9", 0, "north", "south"))
    rectangle = json.loads((HERE / "valid_rectangle_3x9.json").read_text())
    rectangle["instances"][1]["pose"]["translation_mm_exact"] = point(ex(0), ex(0), ex(9000))
    write_json("valid_rectangle_3x9.json", rectangle)

    triangle = base("valid_triangle_ring")
    centers = [
        (ex(0), ex(0, 1000), 6), (ex(1500), ex(0, 500), 4),
        (ex(1500), ex(0, -500), 2), (ex(0), ex(0, -1000), 0),
        (ex(-1500), ex(0, -500), 10), (ex(-1500), ex(0, 500), 8),
    ]
    triangle["instances"] = [instance(f"tri{i}", "triangle", x=x, z=z, yaw=yaw)
                             for i, (x, z, yaw) in enumerate(centers)]
    triangle["connections"] = [{
        "a": ref(f"tri{i}", "left"), "b": ref(f"tri{(i + 1) % 6}", "right"), "kind": "edge",
    } for i in range(6)]
    triangle["rooms"] = [room(f"room{i}", [f"tri{i}"]) for i in range(6)]
    triangle["circulation_links"] = [{
        "kind": "walk", "landings": [
            landing(f"room{i}", f"tri{i}", "left"),
            landing(f"room{(i + 1) % 6}", f"tri{(i + 1) % 6}", "right"),
        ],
    } for i in range(6)]
    write_json("valid_triangle_ring.json", triangle)

    write_json("valid_vertical_core.json", vertical_fixture("valid_vertical_core"))
    write_json("valid_door.json", door_fixture("valid_door"))
    write_json("valid_hybrid_dock.json", hybrid_fixture("valid_hybrid_dock"))

    metric = base("valid_metric")
    metric["placement_class"] = "metric"
    metric["catalog"] = "catalog.json"
    metric["storeys"] = [{"id": "ground", "floor_up_mm": 1200}]
    metric["instances"] = [{"id": "prop", "piece": "metric_prop", "pose": {
        "translation_mm": [100, 200, 300], "rotation_quat_xyzw": [0, 0, 0, 1],
    }}]
    metric["rooms"] = [room("mount_space", ["prop"])]
    write_json("valid_metric.json", metric)

    invalid = base("invalid_off_lattice_socket")
    invalid["instances"] = [instance("bad", "off_lattice_square")]
    invalid["expect"] = {"ok": False, "codes": ["C12_SOCKET_NOT_EXACT"]}
    write_json("invalid_off_lattice_socket.json", invalid)

    invalid = base("invalid_c12_yaw_17")
    invalid["instances"] = [instance("bad", "square")]
    invalid["instances"][0]["pose"] = {
        "translation_mm_exact": point(ex(0), ex(0), ex(0)), "yaw_degrees": 17,
    }
    invalid["expect"] = {"ok": False, "codes": ["C12_YAW"]}
    write_json("invalid_c12_yaw_17.json", invalid)

    invalid = door_fixture("invalid_sealed_door", "sealed_door")
    invalid["expect"] = {"ok": False, "codes": ["APERTURE_BLOCKED"]}
    write_json("invalid_sealed_door.json", invalid)

    invalid = vertical_fixture("invalid_stair_capped", "capped_stair", "elevator")
    invalid["expect"] = {"ok": False, "codes": ["APERTURE_BLOCKED"]}
    write_json("invalid_stair_capped.json", invalid)

    invalid = vertical_fixture("invalid_elevator_between_floors", "stair", "bad_elevator")
    invalid["expect"] = {"ok": False, "codes": ["LANDING_HEIGHT"]}
    write_json("invalid_elevator_between_floors.json", invalid)

    invalid = base("invalid_overlapping_foundation")
    invalid["instances"] = [instance("a", "square"), instance("b", "square")]
    invalid["expect"] = {"ok": False, "codes": ["OVERLAP"]}
    write_json("invalid_overlapping_foundation.json", invalid)

    invalid = base("invalid_disconnected_rooms")
    invalid["instances"] = [instance("a", "square"), instance("b", "square", x=ex(4000))]
    invalid["rooms"] = [room("room_a", ["a"]), room("room_b", ["b"])]
    invalid["expect"] = {"ok": False, "codes": ["DISCONNECTED_CIRCULATION"]}
    write_json("invalid_disconnected_rooms.json", invalid)

    invalid = base("invalid_duplicate_instance")
    invalid["instances"] = [instance("same", "square"), instance("same", "square", x=ex(4000))]
    invalid["expect"] = {"ok": False, "codes": ["DUPLICATE_INSTANCE"]}
    write_json("invalid_duplicate_instance.json", invalid)

    invalid = hybrid_fixture("invalid_hybrid_undeclared", declared=False)
    invalid["expect"] = {"ok": False, "codes": ["SO3_BOUNDARY_UNDECLARED"]}
    write_json("invalid_hybrid_undeclared.json", invalid)

    invalid = base("invalid_geometry_interface")
    invalid["instances"] = [instance("bad", "bad_geometry_square")]
    invalid["expect"] = {"ok": False, "codes": ["GEOMETRY_INTERFACE_MISMATCH"]}
    write_json("invalid_geometry_interface.json", invalid)

    print("generated 1 catalog, 7 positive fixtures, 10 negative fixtures, and 2 interface GLBs")


if __name__ == "__main__":
    main()
