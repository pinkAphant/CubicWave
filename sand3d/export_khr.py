"""Step 9 exporter: a sand3d program -> the KHR-grade .glb this kit ships.

Bakes a built sand3d program directly into SI metres and packs the bytes with
tools/anim.py:TaggedGltf so every file satisfies the kit contract:

- Vertex buffers hold true SI metres, +Y up, Y = 0 floor, +Z outward front. Every node
  uses implicit unit scale [1, 1, 1] as expected by KHR_implicit_shapes and Rapier.
- The authored mm Z-up frame maps by Rx(-90): (x, y, z) -> (x, z, -y) / 1000 — a
  proper rotation preserving winding and outward normals.
- Static parts: one node and one box collider per mesh object, node translation =
  the part's bbox centre, so the size-only implicit box sits directly on the part.
  Doorframes split panel_left / panel_right / lintel as separate colliders keeping
  the doorway walkthrough opening clear.
- Moving parts (one s3d.joint per body): vertices rebased around the joint pivot;
  node translation = the pivot in metres; rest rotation identity, so the shipped
  rest pose matches the authored closed pose. The node is named after its JOINT
  (leaf_hinge, gate_raise, sash_slide...) and hangs physically off the static part
  the joint anchors on.
- Layer A (viewer): KHR_node_hoverability + KHR_node_selectability tags, STEP
  open/close animations, KHR_interactivity select-toggle — all from anim.py. A
  vertical-axis revolute range of 90 degrees uses anim.py's exact
  quarter-turn quaternion; other revolutes use a STEP quaternion animation about
  the joint's mapped axis; prismatic joints get STEP translation keys in metres.
  Open = the joint's own right-hand semantics (s3d.pose value 0 -> range max).
- Layer B (physics): KHR_implicit_shapes boxes (each side >= 0.04 m so a 4 mm
  paper tile receives a solid 40 mm collider) + KHR_physics_rigid_bodies:
  statics kinematic with mass 0; leaves dynamic with SI mass from the mesh's real
  volume (divergence theorem) times its material's density, centre of mass from the
  same integral; hinge limits in radians, slide limits in metres, drives per the
  spec (angular pinned 180/18; linear sized to hold the part under gravity).

Uses extensionsUsed exclusively so standard viewers load every asset cleanly.

A program module may declare PIECE_META to tune what this derives:
    {"mass_kg": {node: kg}, "roles": {node: role}, "shapes": {node: shape dict},
     "no_collider": [node, ...], "dynamic_root": bool,
     "colliderMode": "box" | "convexHull" | "trimesh" | "none",
     "joint_drives": {node: {"stiffness": value, "damping": value}},
     "collision_filters": [KHR collision-filter dict, ...], "collider_filter": index,
     "root_node": node, "root_extras": {...},
     "node_extras": {node: {...}}, "scene_extras": {...}}
Everything optional and context-independent.
"""

import json
import math
import re
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(ROOT / "tools"))

import bpy  # noqa: E402  (runs inside .venv-sand3d, which ships it)

import sand3d as s3d  # noqa: E402
from sand3d import _core, joints as J, materials as M  # noqa: E402
from sand3d.urdf import Mechanism  # noqa: E402

from anim import TaggedGltf  # noqa: E402

#: kg per m^3, by sand3d material preset; the fallback is a medium hardwood.
DENSITY = {
    "oak": 700, "walnut": 650, "pine": 520, "birch": 670,
    "steel": 7850, "brushed_steel": 7850, "chrome": 7900, "aluminium": 2700,
    "brass": 8500, "copper": 8900, "painted_metal": 7800,
    "plastic": 1100, "glossy_plastic": 1100, "rubber": 1200,
    "glass": 2500, "ceramic": 2400, "fabric": 300, "velvet": 350, "leather": 900,
    "marble": 2700, "concrete": 2400, "light": 200,
}
DEFAULT_DENSITY = 800.0
MIN_SHAPE_M = 0.04          # no collider thinner than 40 mm: nothing tunnels
ANGULAR_DRIVE = {"stiffness": 180.0, "damping": 18.0}   # pinned by the spec

# default buildingRole, by program family and by part name
_FAMILY_ROLE = [("wall", "wall"), ("frame", "doorframe"), ("door", "doorframe"),
                ("gate", "gate"), ("window", "window"), ("skirt", "skirt"),
                ("facade", "facade"), ("tower", "tower"), ("prop", "prop"),
                ("vice", "vice"), ("roof", "roof"), ("floor", "floor"),
                ("found", "foundation"), ("stairs", "stairs"), ("road", "road"),
                ("sidewalk", "sidewalk")]
_PART_ROLE = [("lintel", "doorframe_lintel"), ("panel", "doorframe_jamb"),
              ("jamb", "doorframe_jamb"), ("head", "window_head"),
              ("foot", "window_foot"), ("apron", "window_apron")]


def _gl(p_mm):
    """Authored mm Z-up -> glTF m Y-up, +Z front (authored -Y). Proper rotation Rx(-90)."""
    x, y, z = p_mm
    return (x / 1000.0, z / 1000.0, -y / 1000.0)


def _gl_dir(v):
    """Direction (unit axis): the same rotation as _gl, no unit change."""
    x, y, z = v
    return (x, z, -y)


def _sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def _cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def _dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def _unit(a):
    n = _dot(a, a) ** 0.5
    return (a[0] / n, a[1] / n, a[2] / n) if n else (0.0, 0.0, 0.0)


def _quat_axis_angle(axis, angle):
    s = math.sin(angle / 2.0)
    return (math.cos(angle / 2.0), axis[0] * s, axis[1] * s, axis[2] * s)


def _principal(axis):
    """(index, sign) of an axis-aligned unit vector in gl space."""
    i = max(range(3), key=lambda k: abs(axis[k]))
    return i, (1.0 if axis[i] >= 0 else -1.0)


def _triangles(ob, W):
    """`ob`'s mesh baked into world gl space: [(p0, p1, p2, uv0, uv1, uv2)], outward."""
    me = ob.data
    me.calc_loop_triangles()
    uvl = me.uv_layers[0].data if me.uv_layers else None
    flip = W.to_3x3().determinant() < 0
    cos = [v.co for v in me.vertices]
    out = []
    for t in me.loop_triangles:
        idx = [t.vertices[0], t.vertices[2], t.vertices[1]] if flip else list(t.vertices)
        ps = [_gl(W @ cos[i]) for i in idx]
        if _dot(_cross(_sub(ps[1], ps[0]), _sub(ps[2], ps[0])), _cross(_sub(ps[1], ps[0]), _sub(ps[2], ps[0]))) < 1e-18:
            continue  # degenerate sliver: never shipped
        if uvl:
            uvs = [tuple(uvl[l].uv) for l in t.loops]
        else:
            n = _unit(_cross(_sub(ps[1], ps[0]), _sub(ps[2], ps[0])))
            a = 0 if abs(n[0]) >= abs(n[1]) and abs(n[0]) >= abs(n[2]) else (1 if abs(n[1]) >= abs(n[2]) else 2)
            b = {0: (1, 2), 1: (0, 2), 2: (0, 1)}[a]     # box projection, 1 UV = 1 m
            uvs = [(p[b[0]], p[b[1]]) for p in ps]
        out.append((*ps, *uvs))
    return out


def _geom(tris):
    """kitlib geometry dict from triangles: flat normals (the kit look), box-planar UVs."""
    pos, nrm, uv, idx = [], [], [], []
    for p0, p1, p2, u0, u1, u2 in tris:
        rp0 = tuple(round(c, 6) for c in p0)
        rp1 = tuple(round(c, 6) for c in p1)
        rp2 = tuple(round(c, 6) for c in p2)
        n = _unit(_cross(_sub(rp1, rp0), _sub(rp2, rp0)))
        if n == (0.0, 0.0, 0.0):
            continue
        base = len(pos)
        for rp, u in ((rp0, u0), (rp1, u1), (rp2, u2)):
            pos.append(rp)
            nrm.append(tuple(round(c, 6) for c in n))
            uv.append((round(u[0], 6), round(u[1], 6)))
        idx += [base, base + 1, base + 2]
    return {"pos": pos, "nrm": nrm, "uv": uv, "idx": idx}


def _volume_centroid(tris):
    """Signed volume (m^3) and volume centroid by the divergence theorem; closed
    outward-wound meshes give a positive volume."""
    v6, c = 0.0, (0.0, 0.0, 0.0)
    for p0, p1, p2, *_ in tris:
        k = _dot(p0, _cross(p1, p2))
        v6 += k
        c = tuple(c[i] + k * (p0[i] + p1[i] + p2[i]) / 4.0 for i in range(3))
    # v6 = Σk (6× the signed tet volume): volume = |v6|/6, centroid = c/v6 = Σk(Σp)/4 / Σk
    v = v6 / 6.0
    return (abs(v), tuple(x / v6 for x in c)) if abs(v6) > 1e-12 else (0.0, (0.0, 0.0, 0.0))


def _bbox(tris):
    pts = [p for t in tris for p in t[:3]]
    lo = tuple(min(p[k] for p in pts) for k in range(3))
    hi = tuple(max(p[k] for p in pts) for k in range(3))
    return lo, hi


def _shape_for(tris, override):
    if override is not None:
        return override
    lo, hi = _bbox(tris)
    return {"type": "box", "box": {"size": [round(max(MIN_SHAPE_M, hi[k] - lo[k]), 6) for k in range(3)]}}


def _density(tag):
    if tag is None:
        return DEFAULT_DENSITY
    kind = M.look(tag).get("kind")
    if kind is None and isinstance(tag, str):
        try:
            kind = json.loads(tag).get("kind")
        except Exception:
            kind = None
    return DENSITY.get(kind, DEFAULT_DENSITY)


class _Materials:
    """sand3d material tags -> kitlib-style glTF materials (emission via
    KHR_materials_emissive_strength, alpha via BLEND)."""

    def __init__(self, g):
        self.g, self.map = g, {}

    def index(self, tag):
        if tag in self.map:
            return self.map[tag]
        if tag is None:
            rgba, rough, metal, emis, opac = (0.6, 0.6, 0.6, 1.0), 0.86, 0.0, 0.0, 1.0
            name = "kit_default"
        else:
            v = M.look(tag)
            rgba, rough, metal = M._linear(v["color"]), v["roughness"], v["metallic"]
            emis, opac, name = v["emission"], v["opacity"], M._name(tag)
        mat = {"name": name,
               "pbrMetallicRoughness": {"baseColorFactor": [*rgba], "metallicFactor": metal,
                                        "roughnessFactor": rough},
               "doubleSided": False}
        if opac < 1.0:
            mat["alphaMode"] = "BLEND"
            mat["pbrMetallicRoughness"]["baseColorFactor"][3] = opac
        if emis > 0.0:
            mat["emissiveFactor"] = list(rgba[:3])
            mat["extensions"] = {"KHR_materials_emissive_strength": {"emissiveStrength": emis}}
            self.g.extensions_used.add("KHR_materials_emissive_strength")
        self.g.materials.append(mat)
        self.map[tag] = len(self.g.materials) - 1
        return self.map[tag]


class PhysicsGltf(TaggedGltf):
    """TaggedGltf plus root-level physics extensions (anim.py stays untouched)."""

    def __init__(self):
        super().__init__(generator="cubicwave-kit/0.9-export_khr/1.0")
        self.root_extensions = {}
        self.scene_extras = None

    def add_multi_mesh(self, name, prim_list):
        """Add one glTF mesh with multiple material primitives: [(geom, material_idx), ...]."""
        primitives = []
        for geom, material in prim_list:
            pos, nrm, uv, idx = geom["pos"], geom["nrm"], geom["uv"], geom["idx"]
            vb = lambda seq, n: b"".join(struct.pack("<%df" % n, *v) for v in seq)
            code = "u16" if len(pos) < 65536 else "u32"
            ifmt = "<H" if code == "u16" else "<I"
            vp = self._view(vb(pos, 3), 34962)
            vn = self._view(vb(nrm, 3), 34962)
            vt = self._view(vb(uv, 2), 34962)
            vi = self._view(b"".join(struct.pack(ifmt, i) for i in idx), 34963)
            lo = [min(p[k] for p in pos) for k in range(3)]
            hi = [max(p[k] for p in pos) for k in range(3)]
            ap = self._accessor(vp, "f32", len(pos), "VEC3", {"min": lo, "max": hi})
            an = self._accessor(vn, "f32", len(nrm), "VEC3")
            at = self._accessor(vt, "f32", len(uv), "VEC2")
            ai = self._accessor(vi, code, len(idx), "SCALAR")
            primitives.append({
                "attributes": {"POSITION": ap, "NORMAL": an, "TEXCOORD_0": at},
                "indices": ai,
                "material": material,
                "mode": 4,
            })
        self.meshes.append({"name": name, "primitives": primitives})
        return len(self.meshes) - 1

    def write(self, path):
        scene0 = {"name": "kit", "nodes": self.root}
        if self.scene_extras:
            scene0["extras"] = self.scene_extras
        doc = {
            "asset": {"version": "2.0", "generator": self.generator},
            "scene": 0,
            "scenes": [scene0],
            "nodes": self.nodes,
            "meshes": self.meshes,
            "materials": self.materials,
            "accessors": self.accessors,
            "bufferViews": self.views,
            "buffers": [{"byteLength": len(self.bin)}],
        }
        if self.animations:
            doc["animations"] = self.animations
        if self.extensions_used:
            doc["extensionsUsed"] = sorted(self.extensions_used)
        ext = {}
        if "KHR_interactivity" in self.extensions_used:
            graph = {k: v for k, v in self.interactivity.items() if v}
            ext["KHR_interactivity"] = {"graph": 0, "graphs": [graph]}
        ext.update(self.root_extensions)
        if ext:
            doc["extensions"] = ext
        if self.textures:
            doc["textures"] = self.textures
            doc["images"] = self.images
            doc["samplers"] = self.samplers
        js = json.dumps(doc, separators=(",", ":"), sort_keys=True).encode("utf-8")
        while len(js) % 4:
            js += b" "
        body = bytearray(self.bin)
        while len(body) % 4:
            body.append(0)
        total = 12 + 8 + len(js) + 8 + len(body)
        with open(path, "wb") as fh:
            fh.write(struct.pack("<III", 0x46546C67, 2, total))
            fh.write(struct.pack("<II", len(js), 0x4E4F534A))
            fh.write(js)
            fh.write(struct.pack("<II", len(body), 0x004E4942))
            fh.write(body)
        return total


def _add_anim(g, node, keys, quat):
    """STEP animation with explicit values: quaternions (VEC4) or translations (VEC3)."""
    times = [float(t) for t, _ in keys]
    data = [tuple(v) for _, v in keys]
    comp, atype = (4, "VEC4") if quat else (3, "VEC3")
    vt = g._view(struct.pack("<%df" % len(times), *times))
    vv = g._view(b"".join(struct.pack("<%df" % comp, *v) for v in data))
    at = g._accessor(vt, "f32", len(times), "SCALAR", {"min": [min(times)], "max": [max(times)]})
    flat = [c for v in data for c in v]
    av = g._accessor(vv, "f32", len(data), atype,
                     {"min": [min(flat[i::comp]) for i in range(comp)],
                      "max": [max(flat[i::comp]) for i in range(comp)]})
    g.animations.append({"name": f"{g.nodes[node]['name']}::{len(g.animations)}",
                         "channels": [{"sampler": 0, "target": {"node": node, "path": "rotation" if quat else "translation"}}],
                         "samplers": [{"input": at, "output": av, "interpolation": "STEP"}]})
    return len(g.animations) - 1


def _rebase(tris, d):
    """Shift every triangle's points by `d` (the pivot), UVs untouched."""
    out = []
    for p0, p1, p2, *uvs in tris:
        out.append((tuple(round(p0[k] - d[k], 6) for k in range(3)),
                    tuple(round(p1[k] - d[k], 6) for k in range(3)),
                    tuple(round(p2[k] - d[k], 6) for k in range(3)), *uvs))
    return out


def _motion_keys(j, axis_gl, pivot_gl):
    """((open, close), quat?) for the joint's own semantics: pose 0 -> range max.
    Vertical 90-degree revolute joints use anim.py's exact quarter turns (an int);
    other revolutes a STEP quaternion about the mapped axis; slides STEP translations."""
    lo, hi = (j.get("range") or (0.0, 0.0))
    if j["kind"] == "prismatic":
        span_m = (hi - lo) / 1000.0
        open_t = tuple(round(pivot_gl[k] + axis_gl[k] * span_m, 6) for k in range(3))
        return (open_t, tuple(round(c, 6) for c in pivot_gl)), False
    # A free axle gets a quarter-turn preview, without a physics stop.
    rad = math.pi / 2 if j["kind"] == "continuous" else math.radians(hi - lo)
    i, s = _principal(axis_gl)
    if i == 1 and abs(rad - math.pi / 2) < 1e-9:
        return (int(s), 0), True                     # exact quarter turns about +Y
    q = _quat_axis_angle(axis_gl, rad)
    return (q, (0.0, 0.0, 0.0, 1.0)), True


CONVEX_OUTPUTS = {
    "roof_gable_3x3.glb", "roof_triangle_3m.glb", "roof_ridge_3m.glb",
    "foundation_triangle_3m.glb", "floor_triangle_3m.glb",
}
TRIMESH_OUTPUTS = {
    "R_Straight_6x6.glb", "R_Crosswalk_6x6.glb", "R_Intersection_6x6.glb",
    "S_AccessibleRamp_3x6.glb", "S_Corner_12gon_R3.glb",
}


def export_piece(obj, path, meta=None):
    """Export one built (and seated) sand3d piece as a KHR-grade .glb. Returns a
    summary for the manifest: nodes, joints, colliders, masses."""
    meta = meta or {}
    out_path = Path(path)
    out_name = out_path.name
    no_collider = set(meta.get("no_collider") or ())
    collider_mode = meta.get("colliderMode")
    collision_filters = meta.get("collision_filters") or []
    collider_filter = meta.get("collider_filter")
    if collider_filter is not None and (
            type(collider_filter) is not int or not 0 <= collider_filter < len(collision_filters)):
        raise ValueError("export_khr: collider_filter must index collision_filters")
    root = getattr(obj, "root", obj)
    mech = Mechanism(root)
    mech.check()
    g = PhysicsGltf()
    mats = _Materials(g)
    world = {ob.as_pointer(): _core.world(ob) for ob in mech.members}
    body_of = {ob.as_pointer(): mech.body(ob) for ob in mech.members}

    used = set()

    def fresh(base):
        n, k = base, 1
        while n in used:
            k += 1
            n = f"{base}_{k}"
        used.add(n)
        return n

    family = next((r for p, r in _FAMILY_ROLE if _core.given_name(root).startswith(p)), "static")
    shapes, pjoints = [], []
    collider_count = 0
    matched_no_collider = set()
    node_of = {}          # bpy object pointer -> rigid-body owner node index
    summary = {"joints": [], "mass_kg": {}}

    dyn_root_name = meta.get("root_node") if meta.get("dynamic_root") else None
    statics = sorted(
        (ob for ob in mech.members if ob.type == "MESH" and body_of[ob.as_pointer()] is None),
        key=lambda o: (
            0 if _core.given_name(o) == dyn_root_name else (2 if _core.given_name(o) in no_collider else 1),
            _core.given_name(o),
            o.name,
        ),
    )
    # Emit a chain from its root outward even when the wrist sorts before the shoulder.
    def body_order(body):
        seen = set()
        current = body
        while current is not None:
            ptr = current.as_pointer()
            if ptr in seen:
                raise ValueError("export_khr: cyclic joint ownership")
            seen.add(ptr)
            parent = J.parent_of(current)
            current = body_of.get(parent.as_pointer()) if parent is not None else None
        return len(seen), J.joints_of(body)[0]["name"]

    bodies = sorted(mech.bodies, key=body_order)
    for b in bodies:
        if len(J.joints_of(b)) != 1:
            raise ValueError(f"export_khr: body {_core.given_name(b)!r} carries {len(J.joints_of(b))} joints; "
                             "one joint per body — split the part")
        if not any(ob.type == "MESH" and body_of[ob.as_pointer()] is b for ob in mech.members):
            raise ValueError(f"export_khr: jointed body {_core.given_name(b)!r} has no mesh")

    def make_collider_geom(node_idx, tris, name, moving=False):
        override = (meta.get("shapes") or {}).get(name)
        if override is not None:
            shapes.append(override)
            return {"shape": len(shapes) - 1}
        if moving:
            return {"node": node_idx, "convexHull": True}
        if collider_mode == "box":
            shapes.append(_shape_for(tris, None))
            return {"shape": len(shapes) - 1}
        if collider_mode == "convexHull":
            return {"node": node_idx, "convexHull": True}
        if collider_mode == "trimesh":
            return {"node": node_idx}
        if out_name in CONVEX_OUTPUTS:
            return {"node": node_idx, "convexHull": True}
        if out_name in TRIMESH_OUTPUTS:
            return {"node": node_idx}
        shapes.append(_shape_for(tris, None))
        return {"shape": len(shapes) - 1}

    def physics_node(node_idx, tris, *, moving=False, root_dynamic=False, compound_child=False,
                     skip_collider=False, mass=None, com=None, joint_idx=None, parent_idx=None,
                     role=None, name=None):
        nonlocal collider_count
        node = g.nodes[node_idx]
        node.setdefault("extras", {})["buildingRole"] = role
        if skip_collider:
            return
        phys = {}
        if not compound_child:
            if moving or root_dynamic:
                phys["motion"] = {"isKinematic": False, "mass": round(mass, 3),
                                  "centerOfMass": [round(c, 6) for c in com]}
            else:
                phys["motion"] = {"isKinematic": True, "mass": 0}
        phys["collider"] = {"geometry": make_collider_geom(node_idx, tris, name, moving=moving),
                            "physicsMaterial": 0}
        if collider_filter is not None:
            phys["collider"]["collisionFilter"] = collider_filter
        collider_count += 1
        if moving:
            phys["joint"] = {"joint": joint_idx, "connectedNode": parent_idx, "enableCollision": False}
        node.setdefault("extensions", {})["KHR_physics_rigid_bodies"] = phys

    # -- statics: compound under root when dynamic_root or jointed assembly -----
    compound_statics = bool(dyn_root_name) or (len(bodies) > 0 and len(statics) > 1)
    if compound_statics and statics and _core.given_name(statics[0]) in no_collider:
        raise ValueError(f"export_khr: compound root static {_core.given_name(statics[0])!r} cannot be in no_collider")
    compound_parent_node = None
    compound_parent_centre = None
    for idx_s, ob in enumerate(statics):
        name = fresh(_core.given_name(ob))
        tris = _triangles(ob, world[ob.as_pointer()])
        lo, hi = _bbox(tris)
        centre = tuple(round((lo[k] + hi[k]) / 2.0, 6) for k in range(3))
        tris = _rebase(tris, centre)
        mesh = g.add_mesh(name, _geom(tris), mats.index(M._nearest(ob)))
        is_child = compound_statics and idx_s > 0 and compound_parent_node is not None
        if is_child:
            rel_t = [round(centre[k] - compound_parent_centre[k], 6) for k in range(3)]
            g.nodes.append({"name": name, "mesh": mesh, "translation": rel_t})
            node = len(g.nodes) - 1
            g.nodes[compound_parent_node].setdefault("children", []).append(node)
            node_of[ob.as_pointer()] = compound_parent_node
        else:
            node = g.add_static_node(name, mesh, centre)
            node_of[ob.as_pointer()] = node
            if compound_statics and idx_s == 0:
                compound_parent_node = node
                compound_parent_centre = centre
        role = (meta.get("roles") or {}).get(name)
        if role is None:
            role = next((r for p, r in _PART_ROLE if name.startswith(p)), family)
        mass = com = None
        is_dyn_root = bool(dyn_root_name) and name == dyn_root_name
        if is_dyn_root:
            vol, com = _volume_centroid(tris)
            mass = (meta.get("mass_kg") or {}).get(name, vol * _density(M._nearest(ob)))
            summary["mass_kg"][name] = round(mass, 2)
        if name in no_collider:
            matched_no_collider.add(name)
        skip_col = (name in no_collider) or (collider_mode == "none")
        physics_node(node, tris, root_dynamic=is_dyn_root, compound_child=is_child,
                     skip_collider=skip_col, mass=mass, com=com, role=role, name=name)

    # -- moving parts: vertices rebased on the pivot, node named for the joint --
    for body in bodies:
        j = J.joints_of(body)[0]
        linkage = None
        if j.get("follows") is not None:
            leader = J.joints_of(J.leader_of(body, 0))[j["follows"]]
            if not leader.get("range"):
                raise ValueError(f"export_khr: unbounded leader for {j['name']!r}")
            linkage = {"leader": leader["name"], "ratio": j["ratio"]}
            j = dict(j, range=sorted(v * j["ratio"] for v in leader["range"]))
        if j.get("axis") is None:
            raise ValueError(f"export_khr: joint {j['name']!r} has no axis; the kit needs axis-aligned joints")
        jname = j["name"]
        pivot, axis = J.axis_in_world(body, 0)      # world mm, right-hand semantics
        pivot_gl, axis_gl = _gl(pivot), _gl_dir(axis)
        by_mat = {}
        tris = []
        for ob in (o for o in mech.members if o.type == "MESH" and body_of[o.as_pointer()] is body):
            ob_tris = _rebase(_triangles(ob, world[ob.as_pointer()]), pivot_gl)
            tris.extend(ob_tris)
            midx = mats.index(M._nearest(ob))
            by_mat.setdefault(midx, []).extend(ob_tris)
        name = fresh(jname)
        if len(by_mat) == 1:
            only_mat = next(iter(by_mat))
            mesh = g.add_mesh(name, _geom(by_mat[only_mat]), only_mat)
        else:
            mesh = g.add_multi_mesh(name, [(_geom(ptris), midx) for midx, ptris in by_mat.items()])
        node = g.add_moving_node(name, mesh, pivot_gl)
        if linkage is not None:
            # Consumers can apply this coupling. Core limits alone do not enforce it.
            g.nodes[node].setdefault("extras", {})["sand3dFollower"] = linkage
        node_of[body.as_pointer()] = node

        # mass from the real mesh volume and its material
        vol, com = _volume_centroid(tris)
        mass = (meta.get("mass_kg") or {}).get(name,
               (meta.get("mass_kg") or {}).get(_core.given_name(body),
                                               vol * _density(M._nearest(body))))
        summary["mass_kg"][name] = round(mass, 2)

        # animations: open (pose 0 -> range max) and close, both exact STEP states
        (open_key, _close_key), quat = _motion_keys(j, axis_gl, pivot_gl)
        if not quat:
            a_open = g.add_step_animation(f"{name}_open", node, "translation",
                                          [(0.0, pivot_gl), (1.0, open_key)])
            a_close = g.add_step_animation(f"{name}_close", node, "translation",
                                           [(0.0, open_key), (1.0, pivot_gl)])
        elif isinstance(open_key, int):              # exact quarter turns about +Y
            a_open = g.add_step_animation(f"{name}_open", node, "rotation", [(0.0, 0), (1.0, open_key)])
            a_close = g.add_step_animation(f"{name}_close", node, "rotation", [(0.0, open_key), (1.0, 0)])
        else:                                        # STEP quaternion about the mapped axis
            a_open = _add_anim(g, node, [(0.0, (0.0, 0.0, 0.0, 1.0)), (1.0, open_key)], True)
            a_close = _add_anim(g, node, [(0.0, open_key), (1.0, (0.0, 0.0, 0.0, 1.0))], True)
        g.add_select_to_toggle(node, a_open, a_close)

        # physics: dynamic body, hinge/slide limits, drive, anchored to its static parent
        parent = J.parent_of(body)
        owner = body_of.get(parent.as_pointer()) if parent is not None else None
        anchor_body = owner if owner is not None else parent
        parent_idx = node_of.get(anchor_body.as_pointer()) if anchor_body is not None else None
        # An EMPTY assembly has no exported mesh node. A fixed member of that
        # assembly shares its rigid frame. The anchor below is transformed from
        # the world pivot into the selected member's translation-only frame.
        if (parent_idx is None and parent is not None and parent.type == "EMPTY"
                and body_of.get(parent.as_pointer()) is None):
            descendants = {ob.as_pointer() for ob in parent.children_recursive}
            parent_idx = next((node_of[ob.as_pointer()] for ob in statics
                               if ob.as_pointer() in descendants
                               and _core.given_name(ob) not in no_collider), None)
        if parent_idx is None:
            raise ValueError(f"export_khr: joint {jname!r} anchors on {getattr(parent, 'name', None)!r}, "
                             "which has no node — anchor it on a static part")
        i, s = _principal(axis_gl)
        if j["kind"] == "prismatic":
            span_m = (j["range"][1] - j["range"][0]) / 1000.0
            lo_l, hi_l = (0.0, span_m * s) if s > 0 else (span_m * s, 0.0)
            linear = [{"linearAxes": [k for k in range(3) if k != i], "min": 0, "max": 0},
                      {"linearAxes": [i], "min": lo_l, "max": hi_l},
                      {"angularAxes": [0, 1, 2], "min": 0, "max": 0}]
            k_drive = max(180.0, mass * 9.81 / 0.05)
            drive = [{"type": "linear", "mode": "force", "axis": i, "positionTarget": 0.0,
                      "velocityTarget": 0.0, "stiffness": round(k_drive, 2),
                      "damping": round(0.6 * 2.0 * math.sqrt(k_drive * max(mass, 1.0)), 2)}]
        elif j["kind"] == "continuous":
            linear = [{"linearAxes": [0, 1, 2], "min": 0, "max": 0},
                      {"angularAxes": [k for k in range(3) if k != i], "min": 0, "max": 0}]
            drive = []
        else:
            rad = math.radians(j["range"][1] - j["range"][0])
            lo_a, hi_a = (0.0, rad * s) if s > 0 else (rad * s, 0.0)
            linear = [{"linearAxes": [0, 1, 2], "min": 0, "max": 0},
                      {"angularAxes": [k for k in range(3) if k != i], "min": 0, "max": 0},
                      {"angularAxes": [i], "min": lo_a, "max": hi_a}]
            drive = [{"type": "angular", "mode": "force", "axis": i, "positionTarget": 0.0,
                      "velocityTarget": 0.0, **ANGULAR_DRIVE}]
        drive_override = (meta.get("joint_drives") or {}).get(name) or {}
        if drive_override and not drive:
            raise ValueError(f"export_khr: drive specified for free axle {name!r}")
        if set(drive_override) - {"stiffness", "damping"}:
            raise ValueError(f"export_khr: unsupported joint_drives fields for {name!r}")
        for key, value in drive_override.items():
            if type(value) not in (int, float) or not math.isfinite(value) or value < 0:
                raise ValueError(f"export_khr: {name!r} {key} must be a finite non-negative number")
            drive[0][key] = round(float(value), 2)
        pjoints.append({"limits": linear, "drives": drive} if drive else {"limits": linear})
        j_idx = len(pjoints) - 1
        role = (meta.get("roles") or {}).get(name, f"{family}_leaf")
        # The moving node is at the pivot. Give the other body the same attachment
        # point in its local frame. Static roots here have translation only.
        root = g.nodes[parent_idx]
        origin = root.get("translation", (0, 0, 0))
        anchor = [round(pivot_gl[k] - origin[k], 6) for k in range(3)]
        anchor_idx = len(g.nodes)
        g.nodes.append({"translation": anchor})
        root.setdefault("children", []).append(anchor_idx)
        physics_node(node, tris, moving=True, mass=mass, com=com, joint_idx=j_idx,
                     parent_idx=anchor_idx, role=role, name=name)
        summary["joints"].append(jname)

    if shapes:
        g.root_extensions["KHR_implicit_shapes"] = {"shapes": shapes}
        g.extensions_used.add("KHR_implicit_shapes")
    phys_root = {
        "physicsMaterials": [{"name": "KitSurface", "staticFriction": 0.6, "dynamicFriction": 0.5,
                              "restitution": 0.1}],
    }
    if collision_filters:
        phys_root["collisionFilters"] = collision_filters
    if pjoints:
        phys_root["physicsJoints"] = pjoints
    g.root_extensions["KHR_physics_rigid_bodies"] = phys_root
    g.extensions_used.add("KHR_physics_rigid_bodies")

    root_name = meta.get("root_node")
    if root_name and meta.get("root_extras"):
        for n in g.nodes:
            if n.get("name") == root_name:
                n.setdefault("extras", {}).update(meta["root_extras"])
                break

    node_extras = meta.get("node_extras") or {}
    if node_extras:
        for n in g.nodes:
            if n.get("name") in node_extras:
                n.setdefault("extras", {}).update(node_extras[n["name"]])
    if meta.get("scene_extras"):
        g.scene_extras = dict(meta["scene_extras"])

    if bodies or dyn_root_name:               # jointed pieces AND grabbable props stay selectable
        g.extensions_used.update({"KHR_node_hoverability", "KHR_node_selectability"})
    out_path.parent.mkdir(parents=True, exist_ok=True)
    g.write(str(out_path))
    summary.update({"nodes": len(g.nodes), "colliders": collider_count,
                    "physics_joints": len(pjoints), "animations": len(g.animations),
                    "unused_no_collider": sorted(no_collider - matched_no_collider)})
    return summary
