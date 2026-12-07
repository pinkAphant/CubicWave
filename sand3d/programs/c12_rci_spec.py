"""Data model and deterministic plan expansion for the WO-C12-011 RCI kit.

The JSON files are the durable shape grammar. This module resolves variant heights,
partition plans, exact door keep-clear zones, stair apertures, and furniture poses.
It deliberately has no Blender/sand3d dependency so plan checks stay fast.
"""
from __future__ import annotations

import copy
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RECIPE_DIR = ROOT / "sand3d" / "recipes" / "rci"
ZONES = ("residential", "commercial", "industrial")
VARIANTS = ("light", "medium", "dense")
EXPECTED_SHAPES = {
    "residential": (
        "shack_3x6", "cottage_6x6", "loot_house_6x9", "row_house_3x6",
        "apartment_core_12x12",
    ),
    "commercial": ("shop_6x9", "diner_9x12", "office_floor_12x12", "service_frontage_6x3"),
    "industrial": (
        "workshop_9x12", "warehouse_12x18", "loading_dock_6x3", "utility_pad_6x6",
        "silo_service_corner_6x6",
    ),
}

# Width, depth, height in millimetres. These are construction dimensions, not bounds
# inferred from a render. Yaw 90 swaps the plan width/depth during placement.
FURNITURE_DIMS = {
    "bed": (1200, 2000, 650),
    "table": (1200, 750, 750),
    "chair": (450, 450, 900),
    "counter": (1800, 600, 900),
    "shelf": (1200, 350, 1800),
    "crate": (600, 600, 600),
    "workbench": (1800, 700, 900),
    "locker": (800, 500, 1800),
    "sofa": (1800, 800, 800),
    "desk": (1400, 700, 750),
    "booth": (1800, 1200, 1200),
    "cabinet": (1000, 500, 1200),
    "pallet": (1200, 1000, 150),
    "bench": (1800, 500, 450),
}

_CACHE = None


def load_all_recipes(refresh=False):
    """Load the three zone grammars, with an optional explicit refresh for tests."""
    global _CACHE
    if _CACHE is None or refresh:
        _CACHE = {zone: json.loads((RECIPE_DIR / f"{zone}.json").read_text())
                  for zone in ZONES}
    return _CACHE


def rectangles_overlap(a, b):
    """True only for positive-area overlap; touching exact seams is allowed."""
    return min(a[2], b[2]) - max(a[0], b[0]) > 1e-6 and \
        min(a[3], b[3]) - max(a[1], b[1]) > 1e-6


def rect_union(a, b):
    return [min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3])]


def _rect_center(x, y, w, d):
    return [x - w / 2, y - d / 2, x + w / 2, y + d / 2]


def _oriented_rect(center, tangent, normal, width, depth, back=100):
    """Rectangle around an axis-aligned wall opening, including its swing side."""
    cx, cy = center
    tx, ty = tangent
    nx, ny = normal
    corners = []
    for u, v in ((-width / 2, -back), (width / 2, -back),
                 (width / 2, depth), (-width / 2, depth)):
        corners.append((cx + tx * u + nx * v, cy + ty * u + ny * v))
    xs, ys = [p[0] for p in corners], [p[1] for p in corners]
    return [min(xs), min(ys), max(xs), max(ys)]


def _wall_frame(shape, wall):
    """Return center(u), tangent and inward normal in global plan coordinates."""
    w, d = shape["size_mm"]
    edge = wall.get("edge")
    if edge == "front":
        return lambda u: (u, -d / 2), (1, 0), (0, 1)
    if edge == "rear":
        return lambda u: (-u, d / 2), (-1, 0), (0, -1)
    if edge == "right":
        return lambda u: (w / 2, u), (0, 1), (-1, 0)
    if edge == "left":
        return lambda u: (-w / 2, -u), (0, -1), (1, 0)
    if wall["axis"] == "x":
        normal = wall.get("swing_normal", [0, 1])
        return lambda u: (wall["center_mm"] + u, wall["at_mm"]), (1, 0), normal
    normal = wall.get("swing_normal", [-1, 0])
    return lambda u: (wall["at_mm"], wall["center_mm"] + u), (0, 1), normal


def _opening(raw, shape, wall, variant):
    opening = copy.deepcopy(raw)
    opening.setdefault("sill_mm", 0)
    opening.setdefault("floors", "all" if opening["kind"] == "window" else [wall.get("floor", 0)])
    center_at, tangent, normal = _wall_frame(shape, wall)
    center = center_at(opening["u_mm"])
    opening["center_mm"] = list(center)
    if opening["kind"] in ("door", "rollup"):
        opening.setdefault("access", "interior")
        if opening["kind"] == "rollup":
            opening["leaf"] = {
                "kind": "prismatic", "axis": "Z",
                "range_mm_or_deg": [0, opening["height_mm"]],
            }
        else:
            opening["leaf"] = {
                "kind": "revolute", "axis": "Z", "hinge": "left",
                "range_mm_or_deg": [0, 95],
            }
    if opening["kind"] in ("door", "rollup", "open"):
        depth = 1500 if opening["kind"] == "rollup" else max(1000, opening["width_mm"])
        opening["keep_clear_mm"] = _oriented_rect(
            center, tangent, normal, opening["width_mm"], depth)
    return opening


def _normalize_wall(raw, shape, wall_id, variant):
    wall = copy.deepcopy(raw)
    wall["id"] = wall_id
    wall["openings"] = [_opening(o, shape, wall, variant) for o in raw.get("openings", [])]
    return wall


def _side_windows(shape):
    """Standard real side apertures; counts and dimensions remain grammar data."""
    windows = {"left": [], "right": []}
    count = shape.get("side_window_count", 1)
    length = shape["size_mm"][1]
    sill = shape.get("side_window_sill_mm", 900)
    height = shape.get("side_window_height_mm", 1200)
    width = min(1200, length / (count + 1) - 600)
    for edge in windows:
        for i in range(count):
            u = -length / 2 + (i + 1) * length / (count + 1)
            if edge == "left":
                u = -u
            windows[edge].append({
                "id": f"{edge}_window_{i + 1}", "kind": "window", "u_mm": u,
                "width_mm": width, "height_mm": height, "sill_mm": sill,
            })
    return windows


def _stair_for_floor(shape, floor, storey_height):
    raw = shape["stairs"]
    risers = storey_height // raw.get("rise_mm", 200)
    rise = storey_height // risers
    going = raw.get("going_mm", 250)
    width = raw.get("width_mm", 1000)
    landing = raw.get("landing_depth_mm", 1000)
    x, y = raw["start_mm"]
    direction = raw.get("direction", "y+")
    run = risers * going
    if direction == "y+":
        rect = [x - width / 2, y, x + width / 2, y + run]
        landing_rect = [x - width / 2, y + run - going, x + width / 2, y + run + landing]
    elif direction == "y-":
        rect = [x - width / 2, y - run, x + width / 2, y]
        landing_rect = [x - width / 2, y - run - landing, x + width / 2, y - run + going]
    elif direction == "x+":
        rect = [x, y - width / 2, x + run, y + width / 2]
        landing_rect = [x + run - going, y - width / 2, x + run + landing, y + width / 2]
    elif direction == "x-":
        rect = [x - run, y - width / 2, x, y + width / 2]
        landing_rect = [x - run - landing, y - width / 2, x - run + going, y + width / 2]
    else:
        raise ValueError(f"Unsupported stair direction {direction}")
    return {
        "id": f"stair_{floor}_to_{floor + 1}", "floor": floor,
        "target_floor": floor + 1, "start_mm": [x, y], "direction": direction,
        "risers": risers, "rise_mm": rise, "going_mm": going, "width_mm": width,
        "rect_mm": rect, "landing_rect_mm": landing_rect,
        "base_z_mm": floor * storey_height + shape.get("foundation_height_mm", 200),
    }


def _routes(shape, exterior):
    routes = []
    w, d = shape["size_mm"]
    for edge, wall in exterior.items():
        for opening in wall["openings"]:
            if opening["kind"] not in ("door", "rollup") or opening.get("access") not in (
                    "front", "rear", "service"):
                continue
            x, y = opening["center_mm"]
            width = 900 if opening["kind"] == "door" else opening["width_mm"]
            if edge == "front":
                rect = [x - width / 2, -d / 2, x + width / 2, 0]
            elif edge == "rear":
                rect = [x - width / 2, 0, x + width / 2, d / 2]
            elif edge == "right":
                rect = [0, y - width / 2, w / 2, y + width / 2]
            else:
                rect = [-w / 2, y - width / 2, 0, y + width / 2]
            routes.append({
                "id": f"route_{opening['id']}", "floor": 0,
                "rect_mm": rect, "clear_width_mm": width,
                "from": opening["id"], "to": "building_center",
            })
    return routes


def _vehicle_routes(shape):
    routes = copy.deepcopy(shape.get("vehicle_routes", []))
    for route in routes:
        route.setdefault("floor", 0)
    return routes


def _partition_obstacle(wall):
    if wall["axis"] == "x":
        return [wall["center_mm"] - wall["length_mm"] / 2,
                wall["at_mm"] - wall["thickness_mm"] / 2 - 50,
                wall["center_mm"] + wall["length_mm"] / 2,
                wall["at_mm"] + wall["thickness_mm"] / 2 + 50]
    return [wall["at_mm"] - wall["thickness_mm"] / 2 - 50,
            wall["center_mm"] - wall["length_mm"] / 2,
            wall["at_mm"] + wall["thickness_mm"] / 2 + 50,
            wall["center_mm"] + wall["length_mm"] / 2]


def _furniture_candidates(shape, floor, storey_height, obstacles):
    """Resolve preferred poses, then nearby 250 mm lattice poses, deterministically."""
    placed = []
    w, d = shape["size_mm"]
    requests = list(shape.get("furniture", [])) + list(shape.get("dense_furniture", []))
    requests = [item for _area, _index, item in sorted(
        (-FURNITURE_DIMS[r["kind"]][0] * FURNITURE_DIMS[r["kind"]][1], i, r)
        for i, r in enumerate(requests))]
    for index, request in enumerate(requests):
        if request.get("floor", 0) != floor:
            continue
        source_w, source_d, fh = FURNITURE_DIMS[request["kind"]]
        fw, fd = source_w, source_d
        yaw = request.get("yaw", 0)
        if yaw % 180:
            fw, fd = fd, fw
        margin = 150
        xmin, xmax = -w / 2 + margin + fw / 2, w / 2 - margin - fw / 2
        ymin, ymax = -d / 2 + margin + fd / 2, d / 2 - margin - fd / 2
        if xmin > xmax or ymin > ymax:
            raise ValueError(f"{shape['id']}: {request['kind']} cannot fit footprint")
        preferred = request.get("preferred_mm", [0, 0])
        candidates = []
        steps_x = int(math.floor((xmax - xmin) / 250))
        steps_y = int(math.floor((ymax - ymin) / 250))
        for ix in range(steps_x + 1):
            x = xmin + ix * 250
            for iy in range(steps_y + 1):
                y = ymin + iy * 250
                candidates.append((x, y))
        candidates.append(tuple(preferred))
        candidates = sorted(set(candidates),
                            key=lambda p: ((p[0] - preferred[0]) ** 2 +
                                           (p[1] - preferred[1]) ** 2, p[1], p[0]))
        chosen = None
        for x, y in candidates:
            if not (xmin <= x <= xmax and ymin <= y <= ymax):
                continue
            rect = _rect_center(x, y, fw, fd)
            if all(not rectangles_overlap(rect, obstacle) for obstacle in obstacles + placed):
                chosen = (x, y, rect)
                break
        if chosen is None:
            raise ValueError(f"{shape['id']} floor {floor}: no clear pose for {request['kind']}")
        x, y, rect = chosen
        placed.append(rect)
        yield {
            "id": request.get("id", f"{request['kind']}_{index + 1}"),
            "kind": request["kind"], "floor": floor, "yaw": yaw,
            "at_mm": [x, y, floor * storey_height + shape.get("foundation_height_mm", 200)],
            "size_mm": [source_w, source_d, fh], "plan_size_mm": [fw, fd, fh],
            "rect_mm": rect,
            "loot": bool(request.get("loot", False)),
        }


def expanded_recipe(zone, shape_id, variant="medium"):
    """Expand one grammar row into an exact, standalone construction recipe."""
    if variant not in VARIANTS:
        raise ValueError(f"Unknown variant {variant!r}")
    data = load_all_recipes()[zone]
    source = next(s for s in data["shapes"] if s["id"] == shape_id)
    shape = copy.deepcopy(source)
    wall_height = shape.get("wall_height_by_variant_mm", {}).get(
        variant, {"light": 2600, "medium": 2800, "dense": 3000}[variant])
    storey_height = wall_height + 200
    storeys = shape.get("storeys_by_variant", {}).get(variant)
    if storeys is None:
        storeys = shape.get("storeys", 1) + (1 if variant == "dense" and
                                               shape.get("dense_extra_storey") else 0)
    foundation = shape.get("foundation_height_mm", 200)

    side_windows = _side_windows(shape)
    exterior = {}
    for edge in ("front", "rear", "left", "right"):
        raw_wall = {
            "edge": edge, "length_mm": shape["size_mm"][0] if edge in ("front", "rear")
            else shape["size_mm"][1],
            "thickness_mm": shape.get("wall_thickness_mm", 150),
            "openings": list(shape.get("exterior", {}).get(edge, [])) + side_windows.get(edge, []),
        }
        exterior[edge] = _normalize_wall(raw_wall, shape, f"{edge}_wall", variant)

    partition_source = [] if variant == "light" else list(shape.get("partitions", []))
    if variant == "dense":
        partition_source += list(shape.get("dense_partitions", []))
    partitions = []
    for raw in partition_source:
        if raw.get("floor", 0) >= storeys:
            continue
        raw.setdefault("thickness_mm", 100)
        raw.setdefault("axis", "x")
        normalized = _normalize_wall(raw, shape, raw["id"], variant)
        normalized["floor"] = raw.get("floor", 0)
        partitions.append(normalized)

    stairs = []
    floor_openings = []
    if shape.get("stairs"):
        for floor in range(storeys - 1):
            stair = _stair_for_floor(shape, floor, storey_height)
            stairs.append(stair)
            floor_openings.append({
                "id": f"opening_{stair['id']}", "kind": "stair", "floor": floor + 1,
                "rect_mm": rect_union(stair["rect_mm"], stair["landing_rect_mm"]),
                "capped": False,
            })

    pedestrian_routes = _routes(shape, exterior)
    vehicle_routes = _vehicle_routes(shape)
    furniture = []
    for floor in range(storeys):
        obstacles = []
        for wall in list(exterior.values()) + [p for p in partitions if p["floor"] == floor]:
            for opening in wall["openings"]:
                if "keep_clear_mm" in opening and (wall in partitions or floor == 0):
                    obstacles.append(opening["keep_clear_mm"])
        obstacles += [r["rect_mm"] for r in pedestrian_routes if r["floor"] == floor]
        obstacles += [r["rect_mm"] for r in vehicle_routes if r["floor"] == floor]
        obstacles += [o["rect_mm"] for o in shape.get("route_obstacles", [])
                      if o.get("floor", 0) == floor]
        obstacles += [_partition_obstacle(p) for p in partitions if p["floor"] == floor]
        obstacles += [s["rect_mm"] for s in stairs if s["floor"] == floor]
        obstacles += [o["rect_mm"] for o in floor_openings if o["floor"] == floor]
        requests_shape = shape
        if variant == "light":
            requests_shape = copy.deepcopy(shape)
            requests_shape["furniture"] = shape.get("furniture", [])[:shape.get("light_furniture_count", 2)]
            requests_shape["dense_furniture"] = []
        elif variant == "medium":
            requests_shape = copy.deepcopy(shape)
            requests_shape["dense_furniture"] = []
        furniture += list(_furniture_candidates(requests_shape, floor, storey_height, obstacles))

    recipe = {
        "schema": "c12.rci.expanded.v1",
        "id": f"c12_rci_{shape_id}_{variant}", "shape_id": shape_id,
        "program": f"c12_rci_{shape_id}", "zone": zone, "variant": variant,
        "placement_class": "c12", "size_mm": shape["size_mm"],
        "storeys": storeys, "wall_height_mm": wall_height, "storey_height_mm": storey_height,
        "foundation_height_mm": foundation, "wall_thickness_mm": shape.get("wall_thickness_mm", 150),
        "roof": copy.deepcopy(shape.get("roof", {"kind": "flat", "parapet_mm": 400})),
        "roof_interface": {
            "kind": "cell", "z_mm": storeys * storey_height,
            "size_mm": shape["size_mm"], "yaw": 0,
        },
        "exterior": exterior, "partitions": partitions, "stairs": stairs,
        "floor_openings": floor_openings, "furniture": furniture,
        "pedestrian_routes": pedestrian_routes, "vehicle_routes": vehicle_routes,
        "route_obstacles": copy.deepcopy(shape.get("route_obstacles", [])),
        "features": copy.deepcopy(shape.get("features", [])),
        "source": f"sand3d/recipes/rci/{zone}.json#{shape_id}",
    }
    for optional in ("party_wall_pitch_mm", "party_wall_sockets_mm"):
        if optional in shape:
            recipe[optional] = copy.deepcopy(shape[optional])
    return recipe


def all_expanded_recipes():
    return [expanded_recipe(zone, shape_id, variant)
            for zone, shapes in EXPECTED_SHAPES.items()
            for shape_id in shapes for variant in VARIANTS]
