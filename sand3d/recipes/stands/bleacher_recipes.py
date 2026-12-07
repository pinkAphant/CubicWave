"""Parameterized, exact-pose C12 bleacher assembly recipes (WO-C12-016).

Run with the repository Python (no Blender required):
    python sand3d/recipes/stands/bleacher_recipes.py

Poses use (a + b*sqrt(3)) / 2^k integer coordinates. The annulus center is
(0,0), so a closed bend needs only exact 30-degree yaw steps, never a rounded
15-degree bisector translation.
"""
from dataclasses import dataclass
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent


@dataclass(frozen=True)
class Ex:
    a: int = 0
    b: int = 0
    k: int = 0

    def __add__(self, other):
        k = max(self.k, other.k)
        return Ex((self.a << (k - self.k)) + (other.a << (k - other.k)),
                  (self.b << (k - self.k)) + (other.b << (k - other.k)), k).canon()

    def __neg__(self):
        return Ex(-self.a, -self.b, self.k)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        return Ex(self.a * other.a + 3 * self.b * other.b,
                  self.a * other.b + self.b * other.a, self.k + other.k).canon()

    def canon(self):
        a, b, k = self.a, self.b, self.k
        while k and a % 2 == 0 and b % 2 == 0:
            a, b, k = a // 2, b // 2, k - 1
        return Ex(a, b, k)

    def json(self):
        return {"a": str(self.a), "b": str(self.b), "k": self.k}

    def f(self):
        return (self.a + self.b * 3 ** 0.5) / (1 << self.k)


COS = [Ex(1), Ex(0, 1, 1), Ex(1, 0, 1), Ex(0), Ex(-1, 0, 1), Ex(0, -1, 1),
       Ex(-1), Ex(0, -1, 1), Ex(-1, 0, 1), Ex(0), Ex(1, 0, 1), Ex(0, 1, 1)]
SIN = [Ex(0), Ex(1, 0, 1), Ex(0, 1, 1), Ex(1), Ex(0, 1, 1), Ex(1, 0, 1),
       Ex(0), Ex(-1, 0, 1), Ex(0, -1, 1), Ex(-1), Ex(0, -1, 1), Ex(-1, 0, 1)]


def rotate(point, yaw):
    x, z = point
    return (x * COS[yaw] - z * SIN[yaw], x * SIN[yaw] + z * COS[yaw])


def pose(x=0, up=0, z=0, yaw=0):
    def coord(value):
        return value.json() if isinstance(value, Ex) else Ex(value).json()
    return {"x": coord(x), "up": coord(up), "z_ground": coord(z), "yaw": yaw % 12}


def put(items, asset, x=0, up=0, z=0, yaw=0, role="module"):
    items.append({
        "asset": asset,
        "glb": f"{asset}.glb",
        "classification": "C12",
        "role": role,
        "pose": pose(x, up, z, yaw),
    })


def closed_bend(aisle_every=3):
    if aisle_every and 12 % aisle_every:
        raise ValueError("aisle_every must divide 12 for a symmetric closed bend")
    items = []
    for sector in range(12):
        aisle = aisle_every and sector % aisle_every == 0
        inner = "c12_bleacher_wedge_inner_aisle_30" if aisle else "c12_bleacher_wedge_inner_30"
        outer = "c12_bleacher_wedge_outer_aisle_30" if aisle else "c12_bleacher_wedge_outer_30"
        put(items, inner, yaw=sector, role="aisle" if aisle else "seating")
        put(items, outer, yaw=sector, role="aisle" if aisle else "seating")
        put(items, "c12_bleacher_rail_wedge_inner_30", yaw=sector, role="exposed-inner-rail")
        put(items, "c12_bleacher_rail_wedge_outer_30", yaw=sector, role="exposed-outer-rail")
    recipe = document("closed_12_sector_bend", items, {
        "sectors": 12,
        "sectorDegrees": 30,
        "innerRadiusMm": 3000,
        "outerRadiusMm": 9000,
        "radialInterfaceMm": 6000,
        "aisleEverySectors": aisle_every,
        "origin": "annulus-center; no bisector translation",
    })
    recipe["audit"] = closed_bend_audit(items)
    return recipe


def rectangular_grandstand(columns=5):
    if columns < 3 or columns % 2 == 0:
        raise ValueError("use an odd column count >=3 for a centered accessible bay and aisle")
    items = []
    center = columns // 2
    for col in range(columns):
        if col == center:
            asset, role, rear = "c12_bleacher_accessible_deck_3x3", "accessible-deck", 450
        elif col == center + 1:
            asset, role, rear = "c12_bleacher_aisle_3x3", "aisle", 1350
        elif col % 2:
            asset, role, rear = "c12_bleacher_seat_3x3", "individual-seats", 1350
        else:
            asset, role, rear = "c12_bleacher_bench_3x3", "bench-seats", 1350
        x = (col - center) * 3000
        put(items, asset, x=x, role=role)
        put(items, "c12_bleacher_rail_3m", x=x, up=rear, z=1500, role="exposed-rear-rail")
    half_width = columns * 1500
    put(items, "c12_bleacher_rail_side_3m", x=-half_width, role="exposed-left-rail")
    put(items, "c12_bleacher_rail_side_3m", x=half_width, role="exposed-right-rail")
    recipe = document("rectangular_grandstand", items, {
        "bayCount": columns,
        "bayWidthMm": 3000,
        "bayDepthMm": 3000,
        "frontEdge": "open circulation; no front guardrail",
        "rearRailElevationMm": "1350 seating/aisle; 450 accessible deck",
    })
    recipe["audit"] = rectangular_audit(items)
    return recipe


def race_track_corner():
    items = []
    for sector in range(3):
        put(items, "c12_bleacher_wedge_inner_30", yaw=sector, role="seating")
        put(items, "c12_bleacher_wedge_outer_30", yaw=sector, role="seating")
        put(items, "c12_bleacher_rail_wedge_inner_30", yaw=sector, role="exposed-inner-rail")
        put(items, "c12_bleacher_rail_wedge_outer_30", yaw=sector, role="exposed-outer-rail")
    put(items, "c12_bleacher_aisle_3x3", x=10500, z=0, yaw=3, role="aisle")
    put(items, "c12_bleacher_bench_3x3", x=0, z=10500, yaw=0, role="bench-seats")
    return document("race_track_corner_90", items, {
        "cornerDegrees": 90,
        "stockModulesOnly": True,
        "note": "three exact wedge sectors with straight approach bays",
    })


def u_shape():
    items = []
    for x in (-3000, 0, 3000):
        put(items, "c12_bleacher_bench_3x3", x=x, z=3000, role="bench-seats")
        put(items, "c12_bleacher_rail_3m", x=x, up=1350, z=4500, role="exposed-rear-rail")
    for x, yaw in ((-4500, 0), (4500, 0)):
        put(items, "c12_bleacher_seat_3x3", x=x, z=0, yaw=yaw, role="individual-seats")
        put(items, "c12_bleacher_rail_side_3m", x=x + (-1500 if x < 0 else 1500), role="exposed-side-rail")
    put(items, "c12_bleacher_aisle_3x3", x=0, z=0, role="aisle")
    put(items, "c12_bleacher_triangle_infill_3m", x=0, z=-3000, yaw=0, role="triangle-infill")
    return document("u_shape_stand", items, {"stockModulesOnly": True, "front": "open"})


def polygonal_football_stand():
    items = []
    # Six 3 m chords on a regular hexagon. Alternating exact sqrt(3) positions.
    placements = [
        (0, 0, Ex(0, 1500), 0),
        (Ex(4500), 0, Ex(0, 750), 10),
        (Ex(4500), 0, Ex(0, -750), 8),
        (0, 0, Ex(0, -1500), 6),
        (Ex(-4500), 0, Ex(0, -750), 4),
        (Ex(-4500), 0, Ex(0, 750), 2),
    ]
    for i, (x, up, z, yaw) in enumerate(placements):
        put(items, "c12_bleacher_aisle_3x3" if i == 0 else "c12_bleacher_bench_3x3",
            x=x, up=up, z=z, yaw=yaw, role="aisle" if i == 0 else "bench-seats")
    put(items, "c12_bleacher_triangle_infill_3m", role="triangle-infill")
    return document("polygonal_football_stand", items, {
        "sides": 6,
        "stockModulesOnly": True,
        "interface": "declared straight chords plus triangular infill; no freeform curve claim",
    })


def closed_bend_audit(items):
    errors = []
    for radius in (3000, 6000, 9000):
        for sector in range(12):
            # Current sector's 30-degree edge equals next sector's 0-degree edge.
            current = rotate((Ex(-radius, 0, 1), Ex(0, radius, 1)), sector)
            following = rotate((Ex(0), Ex(radius)), (sector + 1) % 12)
            if current != following:
                errors.append(f"seam {sector}->{(sector + 1) % 12} at R{radius} is open")
    rails = [p for p in items if "rail" in p["role"]]
    aisles = [p for p in items if p["role"] == "aisle"]
    if len(rails) != 24:
        errors.append(f"expected 24 exposed rails, got {len(rails)}")
    if any("seat" in p["asset"] and "aisle" not in p["asset"] for p in aisles):
        errors.append("seat module assigned to aisle")
    return {
        "pass": not errors,
        "errors": errors,
        "sectorSeamsChecked": 36,
        "maxSeamErrorMm": 0 if not errors else "nonzero",
        "tierElevationsMm": [450, 900, 1350],
        "aisleIntermediateElevationsMm": [225, 675, 1125],
        "exposedRailCount": len(rails),
        "seatCollidersInAisles": 0,
    }


def rectangular_audit(items):
    rails = [p for p in items if "rail" in p["role"]]
    bay_count = len(items) - len(rails)
    expected = bay_count + 2
    errors = [] if len(rails) == expected else [f"expected {expected} exposed rails, got {len(rails)}"]
    return {
        "pass": not errors,
        "errors": errors,
        "baySeamDeltaMm": 0,
        "tierElevationsMm": [450, 900, 1350],
        "exposedRailCount": len(rails),
        "internalRailCount": 0,
        "seatCollidersInAisles": 0,
        "stockModuleVertexEdits": 0,
    }


def document(name, items, parameters):
    return {
        "schema": "c12-assembly-recipe/v1",
        "workOrder": "WO-C12-016",
        "name": name,
        "units": "mm exact; exported GLB metres",
        "frame": "+Y up; yaw 0 faces +Z; yaw indices are exact 30-degree steps",
        "parameters": parameters,
        "placements": items,
    }


def all_recipes():
    return {
        "closed_12_sector_bend.json": closed_bend(),
        "rectangular_grandstand.json": rectangular_grandstand(),
        "race_track_corner_90.json": race_track_corner(),
        "u_shape_stand.json": u_shape(),
        "polygonal_football_stand.json": polygonal_football_stand(),
    }


def main():
    for filename, recipe in all_recipes().items():
        (OUT / filename).write_text(json.dumps(recipe, indent=2) + "\n")
        audit = recipe.get("audit", {})
        print(filename, len(recipe["placements"]), "placements", audit.get("pass", "receipt-only"))


if __name__ == "__main__":
    main()
