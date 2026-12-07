"""Exact urban assembly recipe gate (WO-C12-010).

C12 instances use exact ``(a + b*sqrt(3))/2**k`` millimetre coordinates and
thirty-degree yaw indices.  C12-hybrid instances use finite unit-quaternion
SO(3) poses only beyond an explicitly declared C12 root boundary.  Metric
instances also use SO(3), but make no C12 root or lattice claim.

The gate checks recipe schema, exact/numeric socket joins, convex-prism
interference, declared clear apertures, vertical datum alignment, circulation
connectivity, functional joint names, and optional direct GLB POSITION evidence.

Run:
  python3 sand3d/c12_assembly_gate.py RECIPE.json [--json]
  python3 sand3d/c12_assembly_gate.py --fixtures [--json]
  python3 sand3d/c12_assembly_gate.py --fixtures --receipt PATH

This is a recipe/interface gate, not a mesh boolean, runtime traversal, or joint
sweep simulator.  See docs/c12-urban-assembly-contract.md for those limits.
"""

from __future__ import annotations

import argparse
import json
import math
import struct
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = ROOT / "sand3d" / "fixtures" / "urban"
DEFAULT_RECEIPT = ROOT / "out_sand3d" / "receipts" / "c12_urban_assembly_gate.txt"
SQRT3 = math.sqrt(3.0)
NUMERIC_EPS_MM = 1e-6
CLASSES = {"c12", "c12-hybrid", "metric"}
AXES = ("x", "up", "z_ground")


# ---------------------------------------------------------------- exact math


def _is_int(value):
    return not isinstance(value, bool) and (
        isinstance(value, int)
        or isinstance(value, str) and value.lstrip("-").isdigit()
    )


@dataclass(frozen=True)
class Ex:
    """An exact millimetre value ``(a + b*sqrt(3)) / 2**k``."""

    a: int
    b: int
    k: int = 0

    def __post_init__(self):
        if not all(_is_int(v) for v in (self.a, self.b, self.k)):
            raise ValueError("a, b and k must be decimal integers")
        a, b, k = int(self.a), int(self.b), int(self.k)
        if k < 0:
            raise ValueError("k must be non-negative")
        while k and a % 2 == 0 and b % 2 == 0:
            a, b, k = a // 2, b // 2, k - 1
        object.__setattr__(self, "a", a)
        object.__setattr__(self, "b", b)
        object.__setattr__(self, "k", k)

    @classmethod
    def parse(cls, raw):
        if not isinstance(raw, dict) or set(raw) != {"a", "b", "k"}:
            raise ValueError("expected an object with exactly a, b, k")
        return cls(raw["a"], raw["b"], raw["k"])

    def __add__(self, other):
        k = max(self.k, other.k)
        return Ex(
            (self.a << (k - self.k)) + (other.a << (k - other.k)),
            (self.b << (k - self.k)) + (other.b << (k - other.k)),
            k,
        )

    def __neg__(self):
        return Ex(-self.a, -self.b, self.k)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        return Ex(
            self.a * other.a + 3 * self.b * other.b,
            self.a * other.b + self.b * other.a,
            self.k + other.k,
        )

    def sign(self):
        """Return -1, 0 or 1 without converting the surd to a float."""
        if self.a == 0 and self.b == 0:
            return 0
        if self.a == 0:
            return 1 if self.b > 0 else -1
        if self.b == 0:
            return 1 if self.a > 0 else -1
        if self.a > 0 and self.b > 0:
            return 1
        if self.a < 0 and self.b < 0:
            return -1
        # Opposite signs: compare a^2 with 3*b^2, then restore the sign.
        left, right = self.a * self.a, 3 * self.b * self.b
        if left == right:
            return 0
        positive = left > right
        return (1 if positive else -1) * (1 if self.a > 0 else -1)

    def f(self):
        return (self.a + self.b * SQRT3) / (1 << self.k)

    def json(self):
        return {"a": self.a, "b": self.b, "k": self.k}

    def __str__(self):
        scale = 1 << self.k
        return f"({self.a}{self.b:+d}*sqrt(3))/{scale}"


EX0 = Ex(0, 0)
EX1 = Ex(1, 0)
COS = [
    Ex(1, 0), Ex(0, 1, 1), Ex(1, 0, 1), Ex(0, 0),
    Ex(-1, 0, 1), Ex(0, -1, 1), Ex(-1, 0), Ex(0, -1, 1),
    Ex(-1, 0, 1), Ex(0, 0), Ex(1, 0, 1), Ex(0, 1, 1),
]
SIN = [
    Ex(0, 0), Ex(1, 0, 1), Ex(0, 1, 1), Ex(1, 0),
    Ex(0, 1, 1), Ex(1, 0, 1), Ex(0, 0), Ex(-1, 0, 1),
    Ex(0, -1, 1), Ex(-1, 0), Ex(0, -1, 1), Ex(-1, 0, 1),
]


def rotate_exact_xz(point, yaw):
    x, z = point
    return x * COS[yaw] - z * SIN[yaw], x * SIN[yaw] + z * COS[yaw]


def _cmp(a, b):
    return (a > b) - (a < b)


def ex_lt(a, b):
    return (a - b).sign() < 0


def ex_lte(a, b):
    return (a - b).sign() <= 0


def ex_min(values):
    best = values[0]
    for value in values[1:]:
        if ex_lt(value, best):
            best = value
    return best


def ex_max(values):
    best = values[0]
    for value in values[1:]:
        if ex_lt(best, value):
            best = value
    return best


# ------------------------------------------------------------- data records


@dataclass
class Piece:
    ident: str
    placement_class: str
    local_exact: bool
    footprint: list
    up_min: object
    up_max: object
    sockets: dict
    apertures: dict
    blockers: dict
    joints: set
    geometry: dict
    base_path: Path


@dataclass
class Instance:
    ident: str
    piece: Piece
    placement_class: str
    exact_pose: bool
    translation: tuple
    yaw: int | None = None
    quaternion: tuple | None = None


# ---------------------------------------------------------- numeric geometry


def _vadd(a, b):
    return tuple(x + y for x, y in zip(a, b))


def _vsub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def _vmul(a, s):
    return tuple(x * s for x in a)


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def _cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def _norm2(a):
    return _dot(a, a)


def _quat_rotate(point, quaternion):
    x, y, z, w = quaternion
    qv = (x, y, z)
    twice = _cross(qv, point)
    return _vadd(point, _vadd(_vmul(twice, 2.0 * w), _vmul(_cross(qv, twice), 2.0)))


def _world_numeric(point, instance):
    numeric_point = tuple(value.f() if isinstance(value, Ex) else value for value in point)
    return _vadd(_quat_rotate(numeric_point, instance.quaternion), instance.translation)


def _prism_vertices(footprint, up_min, up_max, instance):
    local = [(x, up_min, z) for x, z in footprint]
    local += [(x, up_max, z) for x, z in footprint]
    if instance.exact_pose:
        tx, ty, tz = instance.translation
        bottom = [rotate_exact_xz((x, z), instance.yaw) for x, _y, z in local[:len(footprint)]]
        top = [rotate_exact_xz((x, z), instance.yaw) for x, _y, z in local[len(footprint):]]
        return (
            [(x + tx, up_min + ty, z + tz) for x, z in bottom]
            + [(x + tx, up_max + ty, z + tz) for x, z in top]
        )
    return [_world_numeric(point, instance) for point in local]


def _prism_topology(n):
    faces = [tuple(range(n)), tuple(range(n, 2 * n))]
    faces += [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)]
    edges = [(i, (i + 1) % n) for i in range(n)]
    edges += [(i + n, (i + 1) % n + n) for i in range(n)]
    edges += [(i, i + n) for i in range(n)]
    return faces, edges


def exact_prisms_overlap(a_piece, a_inst, b_piece, b_inst):
    """Exact SAT for two upright convex prisms; touching is not interference."""
    a_up = [a_inst.translation[1] + a_piece.up_min, a_inst.translation[1] + a_piece.up_max]
    b_up = [b_inst.translation[1] + b_piece.up_min, b_inst.translation[1] + b_piece.up_max]
    if ex_lte(a_up[1], b_up[0]) or ex_lte(b_up[1], a_up[0]):
        return False
    a_poly = [
        tuple(v + t for v, t in zip(rotate_exact_xz(p, a_inst.yaw),
                                    (a_inst.translation[0], a_inst.translation[2])))
        for p in a_piece.footprint
    ]
    b_poly = [
        tuple(v + t for v, t in zip(rotate_exact_xz(p, b_inst.yaw),
                                    (b_inst.translation[0], b_inst.translation[2])))
        for p in b_piece.footprint
    ]
    for poly in (a_poly, b_poly):
        for i, p in enumerate(poly):
            q = poly[(i + 1) % len(poly)]
            edge = (q[0] - p[0], q[1] - p[1])
            axis = (edge[1], -edge[0])
            if axis[0].sign() == 0 and axis[1].sign() == 0:
                continue
            ap = [p[0] * axis[0] + p[1] * axis[1] for p in a_poly]
            bp = [p[0] * axis[0] + p[1] * axis[1] for p in b_poly]
            if ex_lte(ex_max(ap), ex_min(bp)) or ex_lte(ex_max(bp), ex_min(ap)):
                return False
    return True


def numeric_prisms_overlap(a_vertices, an, b_vertices, bn):
    """Full 3D separating-axis test for convex polygonal prisms."""
    def numeric(vertices):
        return [tuple(value.f() if isinstance(value, Ex) else value for value in point)
                for point in vertices]

    a_vertices, b_vertices = numeric(a_vertices), numeric(b_vertices)
    af, ae = _prism_topology(an)
    bf, be = _prism_topology(bn)

    def face_axes(vertices, faces):
        for face in faces:
            axis = _cross(
                _vsub(vertices[face[1]], vertices[face[0]]),
                _vsub(vertices[face[2]], vertices[face[0]]),
            )
            if _norm2(axis) > 1e-24:
                yield axis

    axes = list(face_axes(a_vertices, af)) + list(face_axes(b_vertices, bf))
    for i, j in ae:
        edge = _vsub(a_vertices[j], a_vertices[i])
        for k, m in be:
            other = _vsub(b_vertices[m], b_vertices[k])
            axis = _cross(edge, other)
            if _norm2(axis) > 1e-24:
                axes.append(axis)
    for axis in axes:
        axis = _vmul(axis, 1.0 / math.sqrt(_norm2(axis)))
        ap = [_dot(p, axis) for p in a_vertices]
        bp = [_dot(p, axis) for p in b_vertices]
        if max(ap) <= min(bp) + NUMERIC_EPS_MM or max(bp) <= min(ap) + NUMERIC_EPS_MM:
            return False
    return True


def _box_to_prism(box):
    lo, hi = box
    footprint = [
        (lo[0], lo[2]), (hi[0], lo[2]), (hi[0], hi[2]), (lo[0], hi[2]),
    ]
    return footprint, lo[1], hi[1]


# --------------------------------------------------------------- GLB evidence


_COMPONENT_FORMAT = {5121: "B", 5123: "H", 5125: "I", 5126: "f"}
_COMPONENT_SIZE = {5121: 1, 5123: 2, 5125: 4, 5126: 4}
_TYPE_COUNT = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}


def read_glb(path):
    data = path.read_bytes()
    if len(data) < 28:
        raise ValueError("file too short")
    magic, version, total = struct.unpack_from("<III", data, 0)
    if magic != 0x46546C67 or version != 2 or total != len(data):
        raise ValueError("bad GLB magic, version, or declared length")
    jlen, jtype = struct.unpack_from("<II", data, 12)
    if jtype != 0x4E4F534A or 20 + jlen + 8 > len(data):
        raise ValueError("missing or invalid JSON chunk")
    doc = json.loads(data[20:20 + jlen])
    offset = 20 + jlen
    blen, btype = struct.unpack_from("<II", data, offset)
    if btype != 0x004E4942 or offset + 8 + blen != len(data):
        raise ValueError("missing or invalid BIN chunk")
    return doc, data[offset + 8:offset + 8 + blen]


def accessor_values(doc, blob, index):
    accessor = doc["accessors"][index]
    view = doc["bufferViews"][accessor["bufferView"]]
    component = accessor["componentType"]
    if component not in _COMPONENT_FORMAT or accessor["type"] not in _TYPE_COUNT:
        raise ValueError("unsupported accessor format")
    count = accessor["count"]
    width = _TYPE_COUNT[accessor["type"]]
    size = _COMPONENT_SIZE[component]
    stride = view.get("byteStride", width * size)
    start = view.get("byteOffset", 0) + accessor.get("byteOffset", 0)
    if start + (count - 1) * stride + width * size > view.get("byteOffset", 0) + view["byteLength"]:
        raise ValueError("accessor exceeds bufferView")
    values = []
    for row in range(count):
        at = start + row * stride
        values.append(struct.unpack_from("<" + _COMPONENT_FORMAT[component] * width, blob, at))
    return values


def _matrix_mul(a, b):
    return tuple(
        tuple(sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3))
        + (sum(a[i][k] * b[k][3] for k in range(3)) + a[i][3],)
        for i in range(3)
    )


def _node_matrix(node):
    if "matrix" in node:
        m = node["matrix"]
        return (
            (m[0], m[4], m[8], m[12]), (m[1], m[5], m[9], m[13]),
            (m[2], m[6], m[10], m[14]),
        )
    translation = node.get("translation", (0.0, 0.0, 0.0))
    scale = node.get("scale", (1.0, 1.0, 1.0))
    rotation = tuple(node.get("rotation", (0.0, 0.0, 0.0, 1.0)))
    matrix = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    if rotation != (0.0, 0.0, 0.0, 1.0):
        # Reuse quaternion rotation to build the basis without external packages.
        matrix = tuple(_quat_rotate(axis, rotation) for axis in ((1, 0, 0), (0, 1, 0), (0, 0, 1)))
        matrix = tuple(tuple(matrix[j][i] for j in range(3)) for i in range(3))
    return tuple(tuple(matrix[i][j] * scale[j] for j in range(3)) + (translation[i],) for i in range(3))


def glb_named_vertices(doc, blob):
    nodes = doc.get("nodes", [])
    result = {}

    def walk(index, parent):
        node = nodes[index]
        world = _matrix_mul(parent, _node_matrix(node))
        if "mesh" in node:
            points = []
            for primitive in doc["meshes"][node["mesh"]].get("primitives", []):
                accessor = primitive.get("attributes", {}).get("POSITION")
                if accessor is None:
                    continue
                for point in accessor_values(doc, blob, accessor):
                    points.append(tuple(
                        sum(world[r][c] * point[c] for c in range(3)) + world[r][3]
                        for r in range(3)
                    ))
            result.setdefault(node.get("name", f"node_{index}"), []).extend(points)
        for child in node.get("children", []):
            walk(child, world)

    identity = ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0))
    scene = doc["scenes"][doc.get("scene", 0)]
    for root in scene.get("nodes", []):
        walk(root, identity)
    return result


# ------------------------------------------------------------------ validator


class AssemblyValidator:
    def __init__(self, recipe, base_path):
        self.recipe = recipe
        self.base_path = Path(base_path)
        self.errors = []
        self.notes = []
        self.pieces = {}
        self.instances = {}
        self.storeys = {}
        self.rooms = {}
        self.boundaries = {}
        self.assembly_class = recipe.get("placement_class") if isinstance(recipe, dict) else None
        self.datum_exact = self.assembly_class != "metric"
        self.tolerance_mm = 0.001
        self._glb_cache = {}

    def error(self, code, message):
        self.errors.append({"code": code, "message": message})

    def exact(self, raw, path):
        try:
            return Ex.parse(raw)
        except (TypeError, ValueError) as exc:
            self.error("EXACT_COORD", f"{path}: {exc}")
            return EX0

    def number(self, raw, path):
        if isinstance(raw, bool) or not isinstance(raw, (int, float)) or not math.isfinite(raw):
            self.error("FINITE_NUMBER", f"{path}: expected a finite number, got {raw!r}")
            return 0.0
        return float(raw)

    def numeric_vector(self, raw, path, length=3):
        if not isinstance(raw, list) or len(raw) != length:
            self.error("VECTOR", f"{path}: expected {length} finite numbers")
            return (0.0,) * length
        return tuple(self.number(v, f"{path}[{i}]") for i, v in enumerate(raw))

    def point(self, obj, path, exact, exact_key="mid_mm_exact", numeric_key="mid_mm"):
        if exact:
            if exact_key not in obj:
                code = ("C12_SOCKET_NOT_EXACT" if exact_key == "mid_mm_exact" else
                        "C12_POSE_NOT_EXACT" if exact_key == "translation_mm_exact" else "EXACT_COORD")
                self.error(code, f"{path}: missing {exact_key}; numeric coordinates cannot claim C12")
                return (EX0, EX0, EX0)
            raw = obj[exact_key]
            if not isinstance(raw, dict):
                self.error("EXACT_COORD", f"{path}.{exact_key}: expected x/up/z_ground object")
                return (EX0, EX0, EX0)
            return tuple(self.exact(raw.get(axis), f"{path}.{exact_key}.{axis}") for axis in AXES)
        if exact_key in obj:
            raw = obj[exact_key]
            if isinstance(raw, dict):
                values = [self.exact(raw.get(axis), f"{path}.{exact_key}.{axis}") for axis in AXES]
                return tuple(v.f() for v in values)
        return self.numeric_vector(obj.get(numeric_key), f"{path}.{numeric_key}")

    def box(self, obj, path, exact):
        if exact:
            lo = self.point(obj, f"{path}.min", True, "min_mm_exact", "min_mm")
            hi = self.point(obj, f"{path}.max", True, "max_mm_exact", "max_mm")
        else:
            lo = self.point(obj, f"{path}.min", False, "min_mm_exact", "min_mm")
            hi = self.point(obj, f"{path}.max", False, "max_mm_exact", "max_mm")
        for i in range(3):
            less = ex_lt(hi[i], lo[i]) if exact else hi[i] < lo[i]
            equal = hi[i] == lo[i] if not exact else (hi[i] - lo[i]).sign() == 0
            if less or equal:
                self.error("BOX_EXTENTS", f"{path}: min must be strictly below max on every axis")
        return lo, hi

    def load_catalog(self):
        if not isinstance(self.recipe, dict):
            self.error("SCHEMA", "recipe root must be an object")
            return {}
        if self.recipe.get("schema") != 1:
            self.error("SCHEMA", "recipe schema must be 1")
        if self.assembly_class not in CLASSES:
            self.error("PLACEMENT_CLASS", f"unknown assembly placement_class {self.assembly_class!r}")
        if "tolerance_mm" in self.recipe:
            self.tolerance_mm = self.number(self.recipe["tolerance_mm"], "tolerance_mm")
            if self.tolerance_mm <= 0 or self.tolerance_mm > 1.0:
                self.error("TOLERANCE", "tolerance_mm must be in (0, 1]")
        pieces = {}
        catalog = self.recipe.get("catalog")
        if catalog:
            path = (self.base_path / catalog).resolve()
            try:
                doc = json.loads(path.read_text())
                if doc.get("schema") != 1 or not isinstance(doc.get("pieces"), dict):
                    raise ValueError("catalog schema must be 1 and pieces must be an object")
                for ident, definition in doc["pieces"].items():
                    pieces[ident] = (definition, path.parent)
            except (OSError, ValueError, TypeError, json.JSONDecodeError) as exc:
                self.error("CATALOG", f"{path}: {exc}")
        for ident, definition in (self.recipe.get("pieces") or {}).items():
            pieces[ident] = (definition, self.base_path)
        return pieces

    def parse_storeys(self):
        for index, raw in enumerate(self.recipe.get("storeys") or []):
            path = f"storeys[{index}]"
            ident = raw.get("id") if isinstance(raw, dict) else None
            if not isinstance(ident, str) or not ident:
                self.error("STOREY", f"{path}: missing id")
                continue
            if ident in self.storeys:
                self.error("DUPLICATE_STOREY", f"duplicate storey {ident!r}")
                continue
            if self.datum_exact:
                floor = self.exact(raw.get("floor_up_mm_exact"), f"{path}.floor_up_mm_exact")
            else:
                if "floor_up_mm_exact" in raw:
                    floor = self.exact(raw["floor_up_mm_exact"], f"{path}.floor_up_mm_exact").f()
                else:
                    floor = self.number(raw.get("floor_up_mm"), f"{path}.floor_up_mm")
            self.storeys[ident] = {"id": ident, "floor": floor}

    def parse_piece(self, ident, definition, base_path):
        path = f"pieces.{ident}"
        if not isinstance(definition, dict):
            self.error("PIECE", f"{path}: expected an object")
            return None
        placement_class = definition.get("placement_class", "c12")
        if placement_class not in CLASSES:
            self.error("PLACEMENT_CLASS", f"{path}: invalid placement_class {placement_class!r}")
            return None
        local_exact = placement_class in {"c12", "c12-hybrid"} or "footprint_mm_exact" in definition
        footprint = []
        if local_exact:
            raw_footprint = definition.get("footprint_mm_exact")
            if not isinstance(raw_footprint, list) or len(raw_footprint) < 3:
                self.error("FOOTPRINT", f"{path}: footprint_mm_exact needs at least three points")
                raw_footprint = []
            for i, raw in enumerate(raw_footprint):
                point = self.point(raw, f"{path}.footprint[{i}]", True, "point_mm_exact", "point_mm")
                footprint.append((point[0], point[2]))
            up_min = self.exact((definition.get("up_mm_exact") or {}).get("min"), f"{path}.up_mm_exact.min")
            up_max = self.exact((definition.get("up_mm_exact") or {}).get("max"), f"{path}.up_mm_exact.max")
            if not ex_lt(up_min, up_max):
                self.error("PIECE_EXTENTS", f"{path}: up min must be below max")
        else:
            raw_footprint = definition.get("footprint_mm")
            if not isinstance(raw_footprint, list) or len(raw_footprint) < 3:
                self.error("FOOTPRINT", f"{path}: footprint_mm needs at least three [x,z] points")
                raw_footprint = []
            for i, raw in enumerate(raw_footprint):
                pair = self.numeric_vector(raw, f"{path}.footprint[{i}]", 2)
                footprint.append(pair)
            up = definition.get("up_mm") or {}
            up_min = self.number(up.get("min"), f"{path}.up_mm.min")
            up_max = self.number(up.get("max"), f"{path}.up_mm.max")
            if up_min >= up_max:
                self.error("PIECE_EXTENTS", f"{path}: up min must be below max")
        self.check_footprint(footprint, local_exact, path)
        sockets = {}
        for name, raw in (definition.get("sockets") or {}).items():
            spath = f"{path}.sockets.{name}"
            if name in sockets or not isinstance(raw, dict):
                self.error("SOCKET", f"{spath}: invalid socket")
                continue
            midpoint = self.point(raw, spath, local_exact)
            if raw.get("kind", "cell") not in {"edge", "top", "cell"}:
                self.error("SOCKET_KIND", f"{spath}: kind must be edge, top, or cell")
            yaw = raw.get("yaw")
            if local_exact:
                if not _is_int(yaw) or not 0 <= int(yaw) <= 11:
                    self.error("SOCKET_YAW", f"{spath}: yaw must be an integer step 0..11")
                    yaw = 0
                yaw = int(yaw)
            sockets[name] = {
                "kind": raw.get("kind", "cell"), "mid": midpoint, "yaw": yaw,
            }
        apertures = {}
        for name, raw in (definition.get("apertures") or {}).items():
            apertures[name] = self.box(raw, f"{path}.apertures.{name}", local_exact)
        blockers = {}
        for name, raw in (definition.get("blockers") or {}).items():
            blockers[name] = self.box(raw, f"{path}.blockers.{name}", local_exact)
        joints = definition.get("joints") or []
        if not isinstance(joints, list) or not all(isinstance(j, str) and j for j in joints):
            self.error("JOINT", f"{path}.joints: expected a list of non-empty names")
            joints = []
        if len(set(joints)) != len(joints):
            self.error("DUPLICATE_JOINT", f"{path}: duplicate functional joint name")
        return Piece(
            ident, placement_class, local_exact, footprint, up_min, up_max,
            sockets, apertures, blockers, set(joints), definition.get("geometry"), Path(base_path),
        )

    def check_footprint(self, poly, exact, path):
        if len(poly) < 3:
            return
        twice_area = []
        for i, p in enumerate(poly):
            q = poly[(i + 1) % len(poly)]
            twice_area.append(p[0] * q[1] - q[0] * p[1])
        area = twice_area[0]
        for value in twice_area[1:]:
            area = area + value
        if (area.sign() <= 0) if exact else area <= 0:
            self.error("FOOTPRINT_WINDING", f"{path}: footprint must be counter-clockwise in x/z with nonzero area")
        signs = []
        for i, p in enumerate(poly):
            q, r = poly[(i + 1) % len(poly)], poly[(i + 2) % len(poly)]
            a, b = (q[0] - p[0], q[1] - p[1]), (r[0] - q[0], r[1] - q[1])
            cross = a[0] * b[1] - a[1] * b[0]
            signs.append(cross.sign() if exact else (1 if cross > 1e-9 else -1 if cross < -1e-9 else 0))
        if any(s <= 0 for s in signs):
            self.error("FOOTPRINT_CONVEX", f"{path}: only strictly convex footprints are supported")

    def parse_instances(self, definitions):
        allowed = {
            "c12": {"c12"},
            "metric": {"metric"},
            "c12-hybrid": {"c12", "c12-hybrid"},
        }.get(self.assembly_class, set())
        for index, raw in enumerate(self.recipe.get("instances") or []):
            path = f"instances[{index}]"
            if not isinstance(raw, dict):
                self.error("INSTANCE", f"{path}: expected an object")
                continue
            ident = raw.get("id")
            if not isinstance(ident, str) or not ident:
                self.error("INSTANCE", f"{path}: missing id")
                continue
            if ident in self.instances:
                self.error("DUPLICATE_INSTANCE", f"duplicate instance id {ident!r}")
                continue
            piece_id = raw.get("piece")
            if piece_id not in definitions:
                self.error("UNKNOWN_PIECE", f"{path}: unknown piece {piece_id!r}")
                continue
            if piece_id not in self.pieces:
                definition, base = definitions[piece_id]
                self.pieces[piece_id] = self.parse_piece(piece_id, definition, base)
            piece = self.pieces[piece_id]
            if piece is None:
                continue
            placement_class = raw.get("placement_class", piece.placement_class)
            if placement_class not in CLASSES:
                self.error("PLACEMENT_CLASS", f"{path}: invalid class {placement_class!r}")
                continue
            if placement_class not in allowed:
                self.error("CLASS_MIX", f"{path}: {placement_class} is not allowed in a {self.assembly_class} assembly")
            exact_pose = placement_class == "c12"
            pose = raw.get("pose") or {}
            if exact_pose:
                translation = self.point(pose, f"{path}.pose", True, "translation_mm_exact", "translation_mm")
                yaw_value = pose.get("yaw")
                if "yaw_degrees" in pose and pose["yaw_degrees"] != 0:
                    self.error("C12_YAW", f"{path}: {pose['yaw_degrees']!r} degrees is not a C12 yaw index 0..11")
                    yaw = 0
                elif not _is_int(yaw_value) or not 0 <= int(yaw_value) <= 11:
                    self.error("C12_YAW", f"{path}.pose.yaw: expected integer step 0..11, got {yaw_value!r}")
                    yaw = 0
                else:
                    yaw = int(yaw_value)
                instance = Instance(ident, piece, placement_class, True, translation, yaw=yaw)
            else:
                translation = self.numeric_vector(pose.get("translation_mm"), f"{path}.pose.translation_mm")
                quaternion = self.numeric_vector(pose.get("rotation_quat_xyzw"), f"{path}.pose.rotation_quat_xyzw", 4)
                norm = math.sqrt(sum(v * v for v in quaternion))
                if abs(norm - 1.0) > 1e-9:
                    self.error("SO3_QUATERNION", f"{path}: quaternion norm {norm:.12g} is not 1 within 1e-9")
                    quaternion = (0.0, 0.0, 0.0, 1.0)
                instance = Instance(ident, piece, placement_class, False, translation, quaternion=quaternion)
            for joint in raw.get("functional_joints") or []:
                if joint not in piece.joints:
                    self.error("JOINT_UNKNOWN", f"{path}: functional joint {joint!r} is not declared by {piece_id}")
            self.instances[ident] = instance
        if self.assembly_class == "c12-hybrid":
            classes = {i.placement_class for i in self.instances.values()}
            if "c12" not in classes or "c12-hybrid" not in classes:
                self.error("HYBRID_ROOT", "c12-hybrid assembly needs at least one exact C12 root and one SO(3) outer instance")

    def socket(self, reference, path):
        if not isinstance(reference, dict):
            self.error("SOCKET_REF", f"{path}: expected instance/socket object")
            return None
        instance = self.instances.get(reference.get("instance"))
        if instance is None:
            self.error("UNKNOWN_INSTANCE", f"{path}: unknown instance {reference.get('instance')!r}")
            return None
        name = reference.get("socket")
        socket = instance.piece.sockets.get(name)
        if socket is None:
            self.error("UNKNOWN_SOCKET", f"{path}: {instance.ident} has no socket {name!r}")
            return None
        if instance.exact_pose:
            x, y, z = socket["mid"]
            rx, rz = rotate_exact_xz((x, z), instance.yaw)
            tx, ty, tz = instance.translation
            point = (rx + tx, y + ty, rz + tz)
            yaw = (socket["yaw"] + instance.yaw) % 12
            return {"instance": instance, "name": name, "point": point, "yaw": yaw,
                    "kind": socket["kind"], "exact": True}
        point = _world_numeric(socket["mid"], instance)
        return {"instance": instance, "name": name, "point": point, "yaw": None,
                "kind": socket["kind"], "exact": False}

    def points_match(self, a, b, path, tolerance=None):
        if a["exact"] and b["exact"]:
            if a["point"] != b["point"]:
                self.error("SOCKET_MISMATCH", f"{path}: exact points differ: {a['point']} != {b['point']}")
                return False
            return True
        tolerance = self.tolerance_mm if tolerance is None else tolerance
        numeric_a = tuple(value.f() if isinstance(value, Ex) else value for value in a["point"])
        numeric_b = tuple(value.f() if isinstance(value, Ex) else value for value in b["point"])
        distance = math.sqrt(sum((x - y) ** 2 for x, y in zip(numeric_a, numeric_b)))
        if distance > tolerance:
            self.error("SOCKET_MISMATCH", f"{path}: numeric interface distance {distance:.9g} mm exceeds {tolerance} mm")
            return False
        return True

    def parse_boundaries(self):
        for index, raw in enumerate(self.recipe.get("so3_boundaries") or []):
            path = f"so3_boundaries[{index}]"
            name = raw.get("name")
            if not isinstance(name, str) or not name or name in self.boundaries:
                self.error("SO3_BOUNDARY", f"{path}: missing or duplicate name")
                continue
            root = self.socket(raw.get("root"), f"{path}.root")
            outer = self.socket(raw.get("outer"), f"{path}.outer")
            tolerance = self.number(raw.get("tolerance_mm", self.tolerance_mm), f"{path}.tolerance_mm")
            if root and (not root["exact"] or root["instance"].placement_class != "c12"):
                self.error("SO3_BOUNDARY_ROOT", f"{path}: root must be an exact C12 socket")
            if outer and (outer["exact"] or outer["instance"].placement_class != "c12-hybrid"):
                self.error("SO3_BOUNDARY_OUTER", f"{path}: outer must be a c12-hybrid SO(3) socket")
            if root and outer:
                self.points_match(root, outer, path, tolerance)
            self.boundaries[name] = {"root": root, "outer": outer, "tolerance": tolerance}
        if self.assembly_class == "c12-hybrid" and not self.boundaries:
            self.error("SO3_BOUNDARY_UNDECLARED", "hybrid assembly has no declared SO(3) boundary")

    def parse_connections(self):
        adjacency = {ident: set() for ident in self.instances}
        boundary_outers = set()
        for index, raw in enumerate(self.recipe.get("connections") or []):
            path = f"connections[{index}]"
            a = self.socket(raw.get("a"), f"{path}.a")
            b = self.socket(raw.get("b"), f"{path}.b")
            if not a or not b:
                continue
            adjacency[a["instance"].ident].add(b["instance"].ident)
            adjacency[b["instance"].ident].add(a["instance"].ident)
            kind = raw.get("kind", "edge")
            boundary_name = raw.get("boundary")
            mixed = a["exact"] != b["exact"]
            if mixed and not boundary_name:
                self.error("SO3_BOUNDARY_UNDECLARED", f"{path}: exact/SO(3) join lacks a named boundary")
            if boundary_name:
                boundary = self.boundaries.get(boundary_name)
                if boundary is None:
                    self.error("SO3_BOUNDARY_UNDECLARED", f"{path}: unknown boundary {boundary_name!r}")
                elif boundary["root"] and boundary["outer"]:
                    def endpoint_key(endpoint):
                        return endpoint["instance"].ident, endpoint["name"]
                    expected = {endpoint_key(boundary["root"]), endpoint_key(boundary["outer"])}
                    if {endpoint_key(a), endpoint_key(b)} != expected:
                        self.error("SO3_BOUNDARY_ENDPOINT", f"{path}: endpoints do not match boundary {boundary_name!r}")
                    boundary_outers.add(boundary["outer"]["instance"].ident)
            elif boundary_name is None and self.assembly_class != "c12-hybrid" and mixed:
                self.error("CLASS_MIX", f"{path}: mixed exact/numeric join outside hybrid assembly")
            self.points_match(a, b, path)
            if kind == "edge":
                if a["kind"] != "edge" or b["kind"] != "edge":
                    self.error("SOCKET_KIND", f"{path}: edge join requires two edge sockets")
                if a["exact"] and b["exact"] and (a["yaw"] - b["yaw"]) % 12 != 6:
                    self.error("SOCKET_YAW_MISMATCH", f"{path}: edge yaws {a['yaw']} and {b['yaw']} are not opposed")
            elif kind == "stack":
                if a["kind"] != "top" or b["kind"] != "top":
                    self.error("SOCKET_KIND", f"{path}: stack join requires two top sockets")
            elif kind != "cell":
                self.error("CONNECTION_KIND", f"{path}: unknown kind {kind!r}")
        if self.assembly_class == "c12-hybrid":
            reachable = set(boundary_outers)
            queue = list(boundary_outers)
            while queue:
                current = queue.pop()
                for other in adjacency.get(current, ()):
                    if other not in reachable:
                        reachable.add(other)
                        queue.append(other)
            for instance in self.instances.values():
                if instance.placement_class == "c12-hybrid" and instance.ident not in reachable:
                    self.error("SO3_BOUNDARY_ORPHAN", f"outer instance {instance.ident!r} is not connected to a declared boundary")

    def parse_rooms_and_circulation(self):
        for index, raw in enumerate(self.recipe.get("rooms") or []):
            path = f"rooms[{index}]"
            ident = raw.get("id")
            if not isinstance(ident, str) or not ident or ident in self.rooms:
                self.error("DUPLICATE_ROOM", f"{path}: missing or duplicate room id")
                continue
            storey = raw.get("storey")
            if storey not in self.storeys:
                self.error("UNKNOWN_STOREY", f"{path}: unknown storey {storey!r}")
            members = raw.get("instances") or []
            for member in members:
                if member not in self.instances:
                    self.error("UNKNOWN_INSTANCE", f"{path}: unknown room member {member!r}")
            self.rooms[ident] = {"id": ident, "storey": storey, "instances": set(members)}
        adjacency = {ident: set() for ident in self.rooms}
        for index, raw in enumerate(self.recipe.get("circulation_links") or []):
            path = f"circulation_links[{index}]"
            kind = raw.get("kind", "walk")
            if kind not in {"walk", "door", "stair", "elevator"}:
                self.error("CIRCULATION_KIND", f"{path}: unknown kind {kind!r}")
                continue
            landings = raw.get("landings") or []
            if len(landings) != 2:
                self.error("LANDING_COUNT", f"{path}: exactly two landings are required")
                continue
            resolved = []
            for j, landing in enumerate(landings):
                lpath = f"{path}.landings[{j}]"
                room = self.rooms.get(landing.get("room"))
                endpoint = self.socket(landing, lpath)
                if room is None:
                    self.error("UNKNOWN_ROOM", f"{lpath}: unknown room {landing.get('room')!r}")
                if room and endpoint and endpoint["instance"].ident not in room["instances"]:
                    self.error("LANDING_ROOM", f"{lpath}: instance is not a member of room {room['id']!r}")
                if room and endpoint and "room_socket" in landing:
                    portal = self.socket(landing["room_socket"], f"{lpath}.room_socket")
                    if portal:
                        if portal["instance"].ident not in room["instances"]:
                            self.error("LANDING_ROOM", f"{lpath}.room_socket: portal instance is not a room member")
                        self.points_match(endpoint, portal, f"{lpath}.room_socket")
                if room and endpoint:
                    storey = self.storeys.get(room["storey"])
                    if storey:
                        actual = endpoint["point"][1]
                        expected = storey["floor"]
                        if endpoint["exact"] and self.datum_exact:
                            if actual != expected:
                                self.error("LANDING_HEIGHT", f"{lpath}: landing up {actual} != storey datum {expected}")
                        elif abs(actual - expected) > self.tolerance_mm:
                            self.error("LANDING_HEIGHT", f"{lpath}: landing up {actual:.9g} != storey datum {expected:.9g} mm")
                if kind in {"door", "stair", "elevator"} and endpoint:
                    aperture_name = landing.get("aperture")
                    if aperture_name not in endpoint["instance"].piece.apertures:
                        self.error("APERTURE_REQUIRED", f"{lpath}: {kind} landing requires declared aperture {aperture_name!r}")
                resolved.append((room, endpoint))
            if len(resolved) == 2 and all(room and endpoint for room, endpoint in resolved):
                (room_a, a), (room_b, b) = resolved
                adjacency[room_a["id"]].add(room_b["id"])
                adjacency[room_b["id"]].add(room_a["id"])
                if kind in {"walk", "door"}:
                    if room_a["storey"] != room_b["storey"]:
                        self.error("LANDING_HEIGHT", f"{path}: {kind} joins different storeys")
                    self.points_match(a, b, path)
                else:
                    if room_a["storey"] == room_b["storey"]:
                        self.error("VERTICAL_LINK", f"{path}: {kind} must join different storeys")
                if "joint" in raw:
                    joint = raw["joint"]
                    owner = self.instances.get(joint.get("instance")) if isinstance(joint, dict) else None
                    if owner is None or joint.get("name") not in owner.piece.joints:
                        self.error("JOINT_UNKNOWN", f"{path}: unknown functional joint {joint!r}")
        if self.rooms:
            unseen = set(self.rooms)
            if unseen:
                first = sorted(unseen)[0]
                seen = {first}
                queue = [first]
                while queue:
                    for other in adjacency[queue.pop()]:
                        if other not in seen:
                            seen.add(other)
                            queue.append(other)
                disconnected = sorted(unseen - seen)
                if disconnected:
                    self.error("DISCONNECTED_CIRCULATION", f"rooms disconnected from {first!r}: {disconnected}")

    def check_overlaps(self):
        instances = sorted(self.instances.values(), key=lambda i: i.ident)
        vertices = {}
        for instance in instances:
            if not instance.exact_pose:
                vertices[instance.ident] = _prism_vertices(
                    instance.piece.footprint, instance.piece.up_min, instance.piece.up_max, instance,
                )
        for i, a in enumerate(instances):
            for b in instances[i + 1:]:
                if a.exact_pose and b.exact_pose:
                    overlap = exact_prisms_overlap(a.piece, a, b.piece, b)
                else:
                    av = vertices.get(a.ident) or _prism_vertices(a.piece.footprint, a.piece.up_min, a.piece.up_max, a)
                    bv = vertices.get(b.ident) or _prism_vertices(b.piece.footprint, b.piece.up_min, b.piece.up_max, b)
                    overlap = numeric_prisms_overlap(av, len(a.piece.footprint), bv, len(b.piece.footprint))
                if overlap:
                    self.error("OVERLAP", f"instances {a.ident!r} and {b.ident!r} interfere with positive volume")

    def check_apertures(self):
        blockers = []
        for instance in self.instances.values():
            for name, box in instance.piece.blockers.items():
                blockers.append((instance, name, box))
        for instance in self.instances.values():
            for aperture_name, aperture in instance.piece.apertures.items():
                af, amin, amax = _box_to_prism(aperture)
                av = _prism_vertices(af, amin, amax, instance)
                for other, blocker_name, blocker in blockers:
                    bf, bmin, bmax = _box_to_prism(blocker)
                    if instance.exact_pose and other.exact_pose:
                        temp_a = Instance(instance.ident, Piece(
                            instance.piece.ident, instance.piece.placement_class, True,
                            af, amin, amax, {}, {}, {}, set(), None, instance.piece.base_path,
                        ), instance.placement_class, True, instance.translation, yaw=instance.yaw)
                        temp_b = Instance(other.ident, Piece(
                            other.piece.ident, other.piece.placement_class, True,
                            bf, bmin, bmax, {}, {}, {}, set(), None, other.piece.base_path,
                        ), other.placement_class, True, other.translation, yaw=other.yaw)
                        blocked = exact_prisms_overlap(temp_a.piece, temp_a, temp_b.piece, temp_b)
                    else:
                        bv = _prism_vertices(bf, bmin, bmax, other)
                        blocked = numeric_prisms_overlap(av, 4, bv, 4)
                    if blocked:
                        self.error(
                            "APERTURE_BLOCKED",
                            f"aperture {instance.ident}.{aperture_name} intersects blocker {other.ident}.{blocker_name}",
                        )

    def check_geometry(self):
        for piece in sorted(self.pieces.values(), key=lambda p: p.ident):
            if piece is None or not piece.geometry:
                continue
            path = f"pieces.{piece.ident}.geometry"
            geometry = piece.geometry
            glb_path = Path(geometry.get("glb", ""))
            if not glb_path.is_absolute():
                glb_path = piece.base_path / glb_path
            glb_path = glb_path.resolve()
            try:
                if glb_path not in self._glb_cache:
                    self._glb_cache[glb_path] = glb_named_vertices(*read_glb(glb_path))
                named = self._glb_cache[glb_path]
            except (OSError, ValueError, KeyError, IndexError, TypeError, struct.error, json.JSONDecodeError) as exc:
                self.error("GEOMETRY_GLB", f"{path}: {glb_path}: {exc}")
                continue
            interfaces = geometry.get("interfaces") or {}
            missing = sorted(set(piece.sockets) - set(interfaces))
            if missing:
                self.error("GEOMETRY_INTERFACE", f"{path}: no shipped-vertex binding for sockets {missing}")
            tolerance = self.number(geometry.get("tolerance_mm", 0.001), f"{path}.tolerance_mm")
            scale = 1.0 if geometry.get("units") == "mm" else 1000.0
            for socket_name, binding in interfaces.items():
                if socket_name not in piece.sockets:
                    self.error("GEOMETRY_INTERFACE", f"{path}: binding names unknown socket {socket_name!r}")
                    continue
                try:
                    points = named[binding["node"]]
                    indices = binding.get("vertex_indices", list(range(len(points))))
                    if not indices or any(not isinstance(i, int) or isinstance(i, bool) or i < 0 or i >= len(points) for i in indices):
                        raise ValueError("vertex_indices are empty or out of range")
                    measured = tuple(sum(points[i][axis] for i in indices) * scale / len(indices) for axis in range(3))
                    expected_raw = piece.sockets[socket_name]["mid"]
                    expected = tuple(v.f() if isinstance(v, Ex) else v for v in expected_raw)
                    deltas = tuple(measured[i] - expected[i] for i in range(3))
                    if any(not math.isfinite(v) or abs(v) > tolerance for v in deltas):
                        self.error(
                            "GEOMETRY_INTERFACE_MISMATCH",
                            f"{path}.{socket_name}: shipped POSITION delta mm {deltas} exceeds {tolerance}",
                        )
                except (KeyError, TypeError, ValueError) as exc:
                    self.error("GEOMETRY_INTERFACE", f"{path}.{socket_name}: {exc}")
            self.notes.append(f"{piece.ident}: direct GLB POSITION interface check against {glb_path.name}")

    def run(self):
        definitions = self.load_catalog()
        if not isinstance(self.recipe, dict):
            return self.result()
        self.parse_storeys()
        self.parse_instances(definitions)
        self.parse_boundaries()
        self.parse_connections()
        self.parse_rooms_and_circulation()
        self.check_overlaps()
        self.check_apertures()
        self.check_geometry()
        return self.result()

    def result(self):
        return {
            "id": self.recipe.get("id") if isinstance(self.recipe, dict) else None,
            "ok": not self.errors,
            "errors": self.errors,
            "notes": self.notes,
            "counts": {
                "instances": len(self.instances),
                "rooms": len(self.rooms),
                "boundaries": len(self.boundaries),
                "error_codes": len({e["code"] for e in self.errors}),
            },
        }


def validate_recipe(recipe, base_path=FIXTURES):
    """Validate an already-loaded recipe.  Returns a JSON-serializable result."""
    return AssemblyValidator(recipe, base_path).run()


def validate_file(path):
    path = Path(path).resolve()
    try:
        recipe = json.loads(path.read_text())
    except (OSError, json.JSONDecodeError) as exc:
        return {"id": str(path), "ok": False,
                "errors": [{"code": "READ_ERROR", "message": str(exc)}],
                "notes": [], "counts": {}}
    return validate_recipe(recipe, path.parent)


def fixture_verdict(path):
    result = validate_file(path)
    try:
        expect = json.loads(Path(path).read_text()).get("expect")
    except (OSError, json.JSONDecodeError):
        expect = None
    if not isinstance(expect, dict) or "ok" not in expect:
        matched = False
        expectation = "missing expect object"
    elif expect["ok"]:
        matched = result["ok"]
        expectation = "PASS"
    else:
        actual = {e["code"] for e in result["errors"]}
        wanted = set(expect.get("codes") or [])
        matched = not result["ok"] and bool(wanted) and wanted <= actual
        expectation = "FAIL codes " + ",".join(sorted(wanted))
    return result, matched, expectation


def format_result(path, result, matched=None, expectation=None):
    lines = [f"== {path.name}: {result['id']}"]
    if expectation is not None:
        lines.append(f"   expected: {expectation}; expectation matched: {str(matched).lower()}")
    lines.append(f"   verdict: {'PASS' if result['ok'] else 'FAIL'}; counts: {json.dumps(result['counts'], sort_keys=True)}")
    lines += [f"   note: {note}" for note in result["notes"]]
    lines += [f"   {error['code']}: {error['message']}" for error in result["errors"]]
    return lines


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("recipe", nargs="?", type=Path)
    source.add_argument("--fixtures", action="store_true", help="validate every expected fixture in sand3d/fixtures/urban")
    parser.add_argument("--json", action="store_true", help="emit machine-readable results")
    parser.add_argument("--receipt", type=Path, help="write a deterministic text receipt")
    args = parser.parse_args(argv)

    if args.fixtures:
        paths = sorted(p for p in FIXTURES.glob("*.json") if p.name != "catalog.json")
        rows = [fixture_verdict(path) for path in paths]
        results = [row[0] for row in rows]
        ok = bool(rows) and all(row[1] for row in rows)
        lines = ["C12 urban assembly fixture gate", "command: python3 sand3d/c12_assembly_gate.py --fixtures"]
        for path, (result, matched, expectation) in zip(paths, rows):
            lines += format_result(path, result, matched, expectation)
        lines.append(f"fixture expectations: {sum(row[1] for row in rows)}/{len(rows)} PASS")
        lines.append(f"C12 URBAN ASSEMBLY GATE: {'PASS' if ok else 'FAIL'}")
    else:
        result = validate_file(args.recipe)
        results = [result]
        ok = result["ok"]
        lines = format_result(args.recipe, result)
        lines.append(f"C12 URBAN ASSEMBLY GATE: {'PASS' if ok else 'FAIL'}")

    print("\n".join(lines))
    if args.json:
        print(json.dumps(results, indent=2, sort_keys=True))
    if args.receipt:
        args.receipt.parent.mkdir(parents=True, exist_ok=True)
        args.receipt.write_text("\n".join(lines) + "\n")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
