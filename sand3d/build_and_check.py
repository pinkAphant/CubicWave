"""Build every sand3d program and check it — authored, metres, and KHR contracts.

Run:  .venv-sand3d/bin/python sand3d/build_and_check.py [--only id1,id2]

1. Authored contract (ground truth of the program, in sand3d's own frame):
   extents to the millimetre, floor at Z=0 after seating, measured with s3d.bbox.
2. Export contract (what ships, written by sand3d/export_khr.py):
   SI metres in the vertex buffers, implicit unit node scale [1, 1, 1], clean snake_case
   node names, KHR_implicit_shapes + KHR_physics_rigid_bodies on every node,
   KHR_interactivity whenever a joint moves, doorframes split into per-member colliders
   keeping doorway openings clear, and the official Khronos
   glTF-Validator reports VALID (0 errors) across out_sand3d/*.glb.
3. Metres contract (2026-11-21): WORLD-space extents recomputed from the shipped
   bytes (every node's TRS applied to every vertex) and verified equal to the
   authored mm / 1000, floor at Y=0.

`--only id[,id...]` builds and checks just those pieces — the Swarm workers' isolated
single-piece gate. Pieces come from the PIECES table (the step-9 21) plus every
entry of sand3d/queue.json (Steps 10-12: {"id", "family", "out", "dims_mm",
["joints"]}), each module optional-declaring PIECE_META for masses/roles/shapes.
"""

import argparse
import importlib.util
import json
import re
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import sand3d as s3d  # noqa: E402
from verify_kit import read_glb, accessor_values  # noqa: E402

from export_khr import export_piece  # noqa: E402

OUT = ROOT / "out_sand3d"
PROGRAMS = ROOT / "sand3d" / "programs"
QUEUE = ROOT / "sand3d" / "queue.json"

# (module, output .glb, authored dims mm sorted-target, joint whose name must ship)
PIECES = [
    ("wall_paper", "wall_paper_3x3x4mm.glb", (3000, 3000, 4), None),
    ("wall_solid", "wall_solid_3x3x200mm.glb", (3000, 3000, 200), None),
    ("wall_cobble", "wall_cobble_3x3_var.glb", (3000, 3000, 300), None),
    ("wall_ashlar", "wall_ashlar_3x3_var.glb", (3000, 3000, 270), None),
    ("frame_single", "frame_single_900x2100.glb", (3000, 3000, 200), None),
    ("frame_double", "frame_double_1800x2100.glb", (3000, 3000, 200), None),
    ("door_hinged_single", "door_hinged_single_900x2100.glb", (3000, 3000, 200), "leaf_hinge"),
    ("door_hinged_double", "door_hinged_double_1800x2100.glb", (3000, 3000, 200), ("hinge_left", "hinge_right")),
    ("gate_portcullis", "gate_portcullis_900x2100.glb", (1100, 200, 2250), "gate_raise"),
    ("gate_arch", "gate_arch_1900x2100.glb", (1900, 150, 2100), ("hinge_left", "hinge_right")),
    # windows
    ("window_casement", "window_casement_900x1200.glb", (3000, 3000, 200), "casement_hinge"),
    ("window_sash", "window_sash_900x1500.glb", (3000, 3000, 200), "sash_slide"),
    ("window_bars", "window_bars_900x900.glb", (3000, 3000, 200), None),
    ("window_fixed", "window_fixed_1800x1200.glb", (3000, 3000, 200), None),
    # Rust-grade skirts
    ("skirt_wood", "skirt_wood_3000x900.glb", (3000, 160, 900), None),
    ("skirt_stone", "skirt_stone_3000x900.glb", (3000, 300, 900), None),
    ("skirt_metal", "skirt_metal_3000x900.glb", (3000, 100, 900), None),
    # RuneScape-grade castle
    ("wall_battlement", "wall_battlement_3x3.glb", (3000, 340, 3000), None),
    ("tower_corner", "tower_corner_1500x4500.glb", (1500, 1500, 4500), None),
    # PS2-era facades
    ("facade_deco", "facade_deco_3x3.glb", (3000, 300, 3000), None),
    ("facade_shopfront", "facade_shopfront_3x3.glb", (3000, 500, 3000), None),
    # C12 corner post
    ("post_c12_r265", "post_c12_r265.glb", (511.941, 511.941, 3002), None),
]

#: pieces whose doorway opening must survive as multiple member colliders
DOORFRAME_PIECES = {"frame_single", "frame_double", "door_hinged_single", "door_hinged_double"}

SUFFIX = re.compile(r"\.\d{3}$")


def load(mod):
    # Asset programs may share a focused sibling helper (for example dock_common).
    # Direct execution already resolves that import; the isolated gate must too.
    programs_path = str(PROGRAMS)
    if programs_path not in sys.path:
        sys.path.insert(0, programs_path)
    spec = importlib.util.spec_from_file_location(mod, PROGRAMS / f"{mod}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def all_pieces():
    """The step-9 table plus whatever queue.json declares, as uniform dicts."""
    out = [{"id": m, "out": f, "dims": w,
            "joints": list(j) if isinstance(j, (list, tuple)) else ([j] if j else []),
            "family": "sand3d", "doorframe": m in DOORFRAME_PIECES}
           for m, f, w, j in PIECES]
    if QUEUE.exists():
        for e in json.loads(QUEUE.read_text()):
            out.append({
                "id": e["id"],
                "out": e["out"],
                "dims": tuple(e["dims_mm"]),
                "joints": list(e.get("joints") or []),
                "family": e.get("family", ""),
                "colliderMode": e.get("colliderMode"),
                "doorframe": bool(e.get("doorframe")) or (e["id"] in DOORFRAME_PIECES),
                "mass_kg": e.get("mass_kg"),
                "socketType": e.get("socketType"),
                "tri_budget": e.get("tri_budget"),
            })
    return out


def authored_extents_mm(obj):
    faces = {s: s3d.bbox(obj, s).origin for s in ("+X", "-X", "+Y", "-Y", "+Z", "-Z")}
    dims = (faces["+X"][0] - faces["-X"][0],
            faces["+Y"][1] - faces["-Y"][1],
            faces["+Z"][2] - faces["-Z"][2])
    return dims, faces["-Z"][2]


def _quat_mat(q):
    x, y, z, w = q
    return ((1 - 2 * (y * y + z * z), 2 * (x * y - w * z), 2 * (x * z + w * y)),
            (2 * (x * y + w * z), 1 - 2 * (x * x + z * z), 2 * (y * z - w * x)),
            (2 * (x * z - w * y), 2 * (y * z + w * x), 1 - 2 * (x * x + y * y)))


def _local(n):
    """A node's local transform as a 3x4 matrix (rows)."""
    if "matrix" in n:
        m = n["matrix"]
        return ((m[0], m[4], m[8], m[12]), (m[1], m[5], m[9], m[13]), (m[2], m[6], m[10], m[14]))
    r = _quat_mat(n["rotation"]) if "rotation" in n else ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    s = n.get("scale", (1.0, 1.0, 1.0))
    t = n.get("translation", (0.0, 0.0, 0.0))
    return tuple(tuple(r[i][j] * s[j] for j in range(3)) + (t[i],) for i in range(3))


def _mul(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3))
                 + (sum(A[i][k] * B[k][3] for k in range(3)) + A[i][3],) for i in range(3))


def world_extents_m(doc, blob):
    """World-space min/max over every POSITION vertex, node TRS applied — the size a
    conforming viewer shows, which is the only size worth calling the file's size."""
    nodes = doc.get("nodes", [])
    lo = hi = None

    def walk(i, M):
        nonlocal lo, hi
        n = nodes[i]
        W = _mul(M, _local(n))
        if "mesh" in n:
            for prim in doc["meshes"][n["mesh"]]["primitives"]:
                for p in accessor_values(doc, blob, prim["attributes"]["POSITION"]):
                    w = tuple(sum(W[r][c] * p[c] for c in range(3)) + W[r][3] for r in range(3))
                    lo = w if lo is None else tuple(min(lo[k], w[k]) for k in range(3))
                    hi = w if hi is None else tuple(max(hi[k], w[k]) for k in range(3))
        for c in n.get("children", []):
            walk(c, W)

    for r in doc["scenes"][doc.get("scene", 0)]["nodes"]:
        walk(r, ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0)))
    return lo, hi


def _merged_meta(mod, piece):
    meta = dict(getattr(mod, "PIECE_META", None) or {})
    if piece.get("colliderMode") and "colliderMode" not in meta:
        meta["colliderMode"] = piece["colliderMode"]
    if piece.get("mass_kg"):
        merged_mass = dict(piece["mass_kg"])
        merged_mass.update(meta.get("mass_kg") or {})
        meta["mass_kg"] = merged_mass
    return meta


def _node_worlds(doc):
    """Map node index -> 3x4 world transform matrix for every node in the active scene."""
    nodes = doc.get("nodes", [])
    worlds = {}

    def walk(idx, M):
        W = _mul(M, _local(nodes[idx]))
        worlds[idx] = W
        for c in nodes[idx].get("children", []):
            walk(c, W)

    for r in doc["scenes"][doc.get("scene", 0)]["nodes"]:
        walk(r, ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0)))
    return worlds


def _convex_hull_2d(pts):
    """Andrew's monotone chain 2D convex hull (CCW) of (x, y) points."""
    uniq = sorted(set((float(x), float(y)) for x, y in pts))
    if len(uniq) <= 2:
        return uniq

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    lower = []
    for p in uniq:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper = []
    for p in reversed(uniq):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


def _seg_intersects_open_rect(p0, p1, xmin, xmax, ymin, ymax):
    """True if segment p0->p1 intersects the open rectangle (xmin, xmax) x (ymin, ymax)."""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    t0, t1 = 0.0, 1.0
    for p, q in ((-dx, p0[0] - xmin), (dx, xmax - p0[0]),
                 (-dy, p0[1] - ymin), (dy, ymax - p0[1])):
        if abs(p) < 1e-12:
            if q <= 0.0:
                return False
        else:
            r = q / p
            if p < 0.0:
                if r > t1:
                    return False
                t0 = max(t0, r)
            else:
                if r < t0:
                    return False
                t1 = min(t1, r)
    if t0 > t1 + 1e-12:
        return False
    tm = 0.5 * (t0 + t1)
    mx, my = p0[0] + tm * dx, p0[1] + tm * dy
    return (xmin + 1e-9 < mx < xmax - 1e-9) and (ymin + 1e-9 < my < ymax - 1e-9)


def _poly2d_blocks_rect(poly, xmin=-0.35, xmax=0.35, ymin=0.10, ymax=1.90):
    """True if a 2D polygon/hull/triangle/segment has interior overlap with (xmin, xmax) x (ymin, ymax)."""
    if not poly:
        return False
    if len(poly) == 1:
        x, y = poly[0]
        return (xmin + 1e-9 < x < xmax - 1e-9) and (ymin + 1e-9 < y < ymax - 1e-9)
    for i in range(len(poly)):
        if _seg_intersects_open_rect(poly[i], poly[(i + 1) % len(poly)], xmin, xmax, ymin, ymax):
            return True
    if len(poly) < 3:
        return False

    def clip_half(pts, inside, intersect):
        out = []
        for i in range(len(pts)):
            a, b = pts[i - 1], pts[i]
            ina, inb = inside(a), inside(b)
            if inb:
                if not ina:
                    out.append(intersect(a, b))
                out.append(b)
            elif ina:
                out.append(intersect(a, b))
        return out

    def ix_x(x_val):
        def fn(a, b):
            t = (x_val - a[0]) / (b[0] - a[0])
            return (x_val, a[1] + t * (b[1] - a[1]))
        return fn

    def ix_y(y_val):
        def fn(a, b):
            t = (y_val - a[1]) / (b[1] - a[1])
            return (a[0] + t * (b[0] - a[0]), y_val)
        return fn

    clipped = clip_half(poly, lambda p: p[0] >= xmin, ix_x(xmin))
    if len(clipped) < 3:
        return False
    clipped = clip_half(clipped, lambda p: p[0] <= xmax, ix_x(xmax))
    if len(clipped) < 3:
        return False
    clipped = clip_half(clipped, lambda p: p[1] >= ymin, ix_y(ymin))
    if len(clipped) < 3:
        return False
    clipped = clip_half(clipped, lambda p: p[1] <= ymax, ix_y(ymax))
    if len(clipped) < 3:
        return False
    area2 = sum(
        clipped[i][0] * clipped[(i + 1) % len(clipped)][1]
        - clipped[(i + 1) % len(clipped)][0] * clipped[i][1]
        for i in range(len(clipped))
    )
    return abs(area2) * 0.5 > 1e-9


def _static_box_aabbs(doc):
    """World-space [lo, hi] for every static (non-jointed) node with an implicit box collider."""
    nodes = doc.get("nodes", [])
    shapes = (doc.get("extensions") or {}).get("KHR_implicit_shapes", {}).get("shapes", [])
    out = []
    worlds = _node_worlds(doc)
    for idx, W in sorted(worlds.items()):
        n = nodes[idx]
        khr = (n.get("extensions") or {}).get("KHR_physics_rigid_bodies") or {}
        if not khr.get("joint"):
            s_idx = (khr.get("collider") or {}).get("geometry", {}).get("shape")
            if s_idx is not None and s_idx < len(shapes) and shapes[s_idx].get("type") == "box":
                sx, sy, sz = shapes[s_idx]["box"]["size"]
                hx, hy, hz = sx * 0.5, sy * 0.5, sz * 0.5
                corners = [
                    tuple(sum(W[r][c] * p[c] for c in range(3)) + W[r][3] for r in range(3))
                    for sx_s in (-hx, hx) for sy_s in (-hy, hy) for sz_s in (-hz, hz)
                    for p in ((sx_s, sy_s, sz_s),)
                ]
                lo = tuple(min(pt[k] for pt in corners) for k in range(3))
                hi = tuple(max(pt[k] for pt in corners) for k in range(3))
                out.append((n.get("name", f"node_{idx}"), lo, hi))
    return out


def _obb_2d_in_z_corridor(W, hx, hy, hz, zmin=-2.0, zmax=2.0):
    """Project an OBB (±hx, ±hy, ±hz) transformed by W onto (X, Y), clipped to z in [zmin, zmax]."""
    corners = [
        tuple(sum(W[r_i][c] * p[c] for c in range(3)) + W[r_i][3] for r_i in range(3))
        for sx_s in (-hx, hx) for sy_s in (-hy, hy) for sz_s in (-hz, hz)
        for p in ((sx_s, sy_s, sz_s),)
    ]
    z_vals = [p[2] for p in corners]
    if max(z_vals) < zmin or min(z_vals) > zmax:
        return []
    if min(z_vals) >= zmin and max(z_vals) <= zmax:
        return [(p[0], p[1]) for p in corners]
    pts_2d = [(p[0], p[1]) for p in corners if zmin <= p[2] <= zmax]
    for i in range(8):
        for bit in (1, 2, 4):
            j = i ^ bit
            if i < j:
                a, b = corners[i], corners[j]
                for z_cut in (zmin, zmax):
                    if (a[2] - z_cut) * (b[2] - z_cut) < 0:
                        t = (z_cut - a[2]) / (b[2] - a[2])
                        pts_2d.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
    return pts_2d


def _clip_tri_z(tri3d, zmin=-2.0, zmax=2.0):
    """Clip a 3D triangle to the slab z in [zmin, zmax] and return (x, y) polygon vertices."""
    zs = (tri3d[0][2], tri3d[1][2], tri3d[2][2])
    if max(zs) < zmin or min(zs) > zmax:
        return []
    if min(zs) >= zmin and max(zs) <= zmax:
        return [(p[0], p[1]) for p in tri3d]

    def clip_plane(pts, keep, t_fn):
        out = []
        for i in range(len(pts)):
            a, b = pts[i - 1], pts[i]
            ka, kb = keep(a), keep(b)
            if kb:
                if not ka:
                    t = t_fn(a, b)
                    out.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]), a[2] + t * (b[2] - a[2])))
                out.append(b)
            elif ka:
                t = t_fn(a, b)
                out.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]), a[2] + t * (b[2] - a[2])))
        return out

    pts = clip_plane(list(tri3d), lambda p: p[2] >= zmin, lambda a, b: (zmin - a[2]) / (b[2] - a[2]))
    if not pts:
        return []
    pts = clip_plane(pts, lambda p: p[2] <= zmax, lambda a, b: (zmax - a[2]) / (b[2] - a[2]))
    return [(p[0], p[1]) for p in pts]


def _static_walkthrough_blockers(doc, blob):
    """Return names/kinds of any static colliders (box, implicit shape, convexHull, or trimesh)
    whose world-space geometry in z in [-2.0, 2.0] intersects the doorway walkthrough core
    |x| < 0.35, y in [0.10, 1.90]."""
    zmin, zmax = -2.0, 2.0
    nodes = doc.get("nodes", [])
    shapes = (doc.get("extensions") or {}).get("KHR_implicit_shapes", {}).get("shapes", [])
    worlds = _node_worlds(doc)
    blockers = []

    for idx, W in sorted(worlds.items()):
        n = nodes[idx]
        khr = (n.get("extensions") or {}).get("KHR_physics_rigid_bodies") or {}
        if khr.get("joint") or "collider" not in khr:
            continue
        geom = (khr.get("collider") or {}).get("geometry") or {}
        cname = n.get("name", f"node_{idx}")

        s_idx = geom.get("shape")
        if s_idx is not None and s_idx < len(shapes):
            sh = shapes[s_idx]
            stype = sh.get("type")
            if stype == "box":
                sx, sy, sz = sh["box"]["size"]
                pts_2d = _obb_2d_in_z_corridor(W, sx * 0.5, sy * 0.5, sz * 0.5, zmin, zmax)
                if pts_2d and _poly2d_blocks_rect(_convex_hull_2d(pts_2d)):
                    blockers.append(f"{cname} (box)")
            elif stype in ("sphere", "capsule", "cylinder"):
                d = sh.get(stype, {})
                if stype == "sphere":
                    r = float(d.get("radius", 0.0))
                    rx = ry = rz = r
                else:
                    r = max(
                        float(d.get("radius", 0.0)),
                        float(d.get("radiusBottom", 0.0)),
                        float(d.get("radiusTop", 0.0)),
                    )
                    hh = float(d.get("height", 0.0)) * 0.5 + (r if stype == "capsule" else 0.0)
                    rx = rz = r
                    ry = hh
                pts_2d = _obb_2d_in_z_corridor(W, rx, ry, rz, zmin, zmax)
                if pts_2d and _poly2d_blocks_rect(_convex_hull_2d(pts_2d)):
                    blockers.append(f"{cname} ({stype})")
            continue

        c_idx = geom.get("node")
        if c_idx is not None and 0 <= c_idx < len(nodes):
            c_node = nodes[c_idx]
            cW = worlds.get(c_idx, _local(c_node))
            if "mesh" not in c_node:
                continue
            prims = doc["meshes"][c_node["mesh"]]["primitives"]
            if geom.get("convexHull"):
                pts_3d = []
                for prim in prims:
                    for p in accessor_values(doc, blob, prim["attributes"]["POSITION"]):
                        pts_3d.append(tuple(
                            sum(cW[r_i][c] * p[c] for c in range(3)) + cW[r_i][3]
                            for r_i in range(3)
                        ))
                if not pts_3d:
                    continue
                z_vals = [p[2] for p in pts_3d]
                if max(z_vals) < zmin or min(z_vals) > zmax:
                    continue
                pts_2d = [(p[0], p[1]) for p in pts_3d]
                if _poly2d_blocks_rect(_convex_hull_2d(pts_2d)):
                    blockers.append(f"{cname} (convexHull)")
            else:
                blocked = False
                for prim in prims:
                    pos = accessor_values(doc, blob, prim["attributes"]["POSITION"])
                    w3d = [
                        tuple(sum(cW[r_i][c] * p[c] for c in range(3)) + cW[r_i][3] for r_i in range(3))
                        for p in pos
                    ]
                    if "indices" in prim:
                        idxs = [row[0] for row in accessor_values(doc, blob, prim["indices"])]
                    else:
                        idxs = list(range(len(w3d)))
                    for k in range(0, len(idxs) - 2, 3):
                        tri_2d = _clip_tri_z((w3d[idxs[k]], w3d[idxs[k + 1]], w3d[idxs[k + 2]]), zmin, zmax)
                        if tri_2d and _poly2d_blocks_rect(tri_2d):
                            blocked = True
                            break
                    if blocked:
                        break
                if blocked:
                    blockers.append(f"{cname} (trimesh)")
    return blockers


def check_piece(piece, manifest, failures):
    mod_id, fname, want, joints = piece["id"], piece["out"], piece["dims"], piece["joints"]
    s3d.empty_scene()                     # clean bpy state: names match the program, no .NNN
    mod = load(mod_id)
    obj = mod.build()
    s3d.at(obj, z=0)                      # seat on the floor
    dims, floor = authored_extents_mm(obj)
    problems = []
    if piece.get("socketType") == "wall":
        if any(abs(dims[k] - want[k]) > 0.5 for k in range(3)):
            problems.append(f"wall ordered dims {tuple(round(d, 1) for d in dims)} != {want}")
    elif any(abs(d - w) > 0.5 for d, w in zip(sorted(round(x, 3) for x in dims), sorted(want))):
        problems.append(f"dims {tuple(round(d, 1) for d in dims)} != {sorted(want)}")
    if abs(floor) > 1e-6:
        problems.append(f"floor Z={floor}")
    eff_meta = _merged_meta(mod, piece)
    summary = export_piece(obj, OUT / fname, meta=eff_meta)
    doc, blob, errs = read_glb(OUT / fname)
    problems += [f"parse: {e}" for e in errs]
    lo, hi = world_extents_m(doc, blob)
    wmm = sorted(round((hi[k] - lo[k]) * 1000.0, 3) for k in range(3))
    if any(abs(a - b) > 0.05 for a, b in zip(wmm, sorted(want))):
        problems.append(f"world extents {wmm} mm != {sorted(want)} mm")
    if abs(lo[1]) > 1e-4:
        problems.append(f"world floor Y={lo[1]} m")
    tris = sum(doc["accessors"][prim["indices"]]["count"] // 3
               for m in doc.get("meshes", []) for prim in m["primitives"])
    budget = piece.get("tri_budget")
    if budget and tris > budget:
        problems.append(f"tris {tris} > budget {budget}")
    if piece.get("socketType") == "wall":
        if abs(lo[0] + 1.5) > 0.001 or abs(hi[0] - 1.5) > 0.001:
            problems.append(f"wall X bounds [{lo[0]:.4f}, {hi[0]:.4f}] != [-1.5, +1.5]")
        if abs(lo[2] + 0.1) > 0.001:
            problems.append(f"wall interior Z_gl={lo[2]:.4f} != -0.1000 (authored Y_max != +100 mm)")
    # KHR contract: scale-free nodes, clean names, layers present
    scaled = [n.get("name") for n in doc.get("nodes", []) if "scale" in n]
    if scaled:
        problems.append(f"scale on nodes: {scaled}")
    dirty = [n.get("name") for n in doc.get("nodes", []) if SUFFIX.search(n.get("name", ""))]
    if dirty:
        problems.append(f".NNN name suffixes: {dirty}")
    used = set(doc.get("extensionsUsed") or [])
    shapes = (doc.get("extensions") or {}).get("KHR_implicit_shapes", {}).get("shapes", [])
    if "KHR_physics_rigid_bodies" not in used:
        problems.append("extensionsUsed missing KHR_physics_rigid_bodies")
    if shapes and "KHR_implicit_shapes" not in used:
        problems.append("extensionsUsed missing KHR_implicit_shapes")
    if joints and "KHR_interactivity" not in used:
        problems.append("KHR_interactivity missing on a jointed piece")
    if set(summary.get("joints", [])) != set(joints) or summary.get("physics_joints", 0) != len(joints):
        problems.append(f"joints exported {summary.get('joints')} (pjoints={summary.get('physics_joints')}) != {joints}")
    if piece.get("mass_kg"):
        for jk, want_kg in piece["mass_kg"].items():
            got_kg = summary.get("mass_kg", {}).get(jk)
            if got_kg is None or abs(got_kg - want_kg) > 0.05:
                problems.append(f"mass '{jk}' got {got_kg} kg != {want_kg} kg")
    if summary.get("unused_no_collider"):
        problems.append(f"unused no_collider entries: {summary['unused_no_collider']}")
    n_colliders = sum(
        1 for n in doc.get("nodes", [])
        if "collider" in ((n.get("extensions") or {}).get("KHR_physics_rigid_bodies") or {})
    )
    if piece.get("doorframe") or mod_id in DOORFRAME_PIECES:
        if n_colliders < 3:
            problems.append(f"doorframe needs >=3 member colliders, got {n_colliders}")
        for cname in _static_walkthrough_blockers(doc, blob):
            problems.append(f"doorframe static collider '{cname}' blocks walkthrough core")
    status = "ok" if not problems else "; ".join(problems)
    dims_s = " x ".join(f"{d:.0f}" for d in dims)
    print(f"{mod_id:<24} {dims_s:<22} {len(doc.get('nodes', [])):>5}  {status}")
    entry = {"file": fname, "program": f"sand3d/programs/{mod_id}.py",
             "family": piece["family"],
             "authored_dims_mm": [round(d) for d in dims],
             "world_dims_mm": wmm,
             "target_mm": list(want), "joints": joints,
             "nodes": len(doc.get("nodes", [])), "colliders": n_colliders,
             "tris": tris,
             "physics_joints": summary.get("physics_joints", 0),
             "mass_kg": summary.get("mass_kg", {}), "ok": not problems}
    for k in ("socketType", "colliderMode"):
        if piece.get(k):
            entry[k] = piece[k]
    if piece.get("tri_budget"):
        entry["tri_budget"] = piece["tri_budget"]
    if piece.get("doorframe"):
        entry["doorframe"] = True
    manifest.append(entry)
    return bool(problems)


def validate(root, names=None):
    """Official Khronos validator over `root`'s .glb files (only `names` if given, so
    --only runs never touch other workers' half-written files). Returns verdicts."""
    import shutil
    import tempfile
    target = root
    tmp = None
    if names is not None:
        tmp = Path(tempfile.mkdtemp(prefix="gltf_validate_only_"))
        for n in names:
            # Real files work on Windows without symlink privilege and prevent the
            # validator shell from falling back to its default output directory.
            shutil.copy2(root / n, tmp / n)
        target = tmp
    print(f"\nKhronos glTF-Validator over {target}/:")
    env = {**os.environ, "GLTF_DIR": str(target)}
    if os.name == "nt":
        # Python resolves `bash` to WSL on this workstation; explicitly carry the
        # directory through WSLENV with path translation instead of scanning out/.
        env["WSLENV"] = ":GLTF_DIR/p" if env.get("WSLENV") else "GLTF_DIR/p"
    if names is not None:
        env["REPORT_OUT"] = ""
    r = subprocess.run(["bash", "tools/validate_external.sh"], cwd=ROOT,
                       env=env, capture_output=True, text=True)
    if tmp is not None:
        shutil.rmtree(tmp, ignore_errors=True)
    verdicts = dict(re.findall(r"FILE: (\S+)\n=+\nVerdict: (\w+)", r.stdout))
    for fname, verdict in sorted(verdicts.items()):
        print(f"  {verdict:<8} {Path(fname).name}")
    expected = len(names) if names is not None else len(list(root.glob("*.glb")))
    if r.returncode != 0 or len(verdicts) != expected:
        print(f"  VALIDATOR ERROR rc={r.returncode} got={len(verdicts)} expected={expected}")
        if r.stderr.strip():
            print(r.stderr.strip())
    return verdicts, r.returncode, expected


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--only", default="",
                    help="comma-separated piece ids to build+check (Swarm single-piece gate)")
    args = ap.parse_args()
    only = {s.strip() for s in args.only.split(",") if s.strip()}

    OUT.mkdir(exist_ok=True)
    pieces = all_pieces()
    if only:
        missing = only - {p["id"] for p in pieces}
        if missing:
            print(f"unknown --only ids: {sorted(missing)}; known: {[p['id'] for p in pieces]}")
            return 2
        pieces = [p for p in pieces if p["id"] in only]

    manifest, failures = [], 0
    print(f"{'piece':<24} {'authored mm':<22} {'nodes':>5}  check")
    for piece in pieces:
        failures += check_piece(piece, manifest, failures)

    verdicts, val_rc, val_expected = validate(OUT, names=[p["out"] for p in pieces] if only else None)
    for fname, verdict in verdicts.items():
        for m in manifest:
            if m["file"] == Path(fname).name and verdict != "VALID":
                m["ok"] = False
        failures += verdict != "VALID"
    if val_rc != 0 or len(verdicts) != val_expected:
        failures += max(1, val_expected - len(verdicts))
    if not only:                          # workers never clobber the shared manifest
        (OUT / "manifest.json").write_text(json.dumps(
            {"family": "sand3d", "pieces": manifest}, indent=2) + "\n")
    print()
    if failures:
        print(f"FAIL {failures}")
        return 1
    print(f"PASS all {len(pieces)} pieces: authored dims exact, world dims in metres "
          f"proven from the files, floors at 0, scale-free nodes, clean names, dual KHR "
          f"layers, joints exported, Khronos validator VALID")
    return 0


if __name__ == "__main__":
    sys.exit(main())
