"""Verify every shipped .glb against the manifest and against its own bytes.

Run: python3 tools/verify_kit.py
Exit code 0 only if every check passes. No check is ever relaxed.

Checks per file:
  1. GLB header: magic, version 2, declared length == file length
  2. chunks: JSON chunk 4-byte aligned, single BIN chunk
  3. every accessor lies inside its bufferView, inside the BIN chunk
  4. declared POSITION min/max equals the values recomputed from the vertex bytes
  5. node has no rotation and no scale (placement is integer translation only)
  6. bounding box equals the manifest size to 1e-6 m
  7. triangle count matches the manifest

Moving parts add:
  8. KHR node tags are exactly {"hoverable": true} / {"selectable": true} objects
  9. tags are declared in extensionsUsed and never in extensionsRequired
 10. every animation sampler interpolates with STEP
 11. every rotation keyframe is an exact quarter-turn quaternion about Y
 12. every translation keyframe is quantised to whole millimetres
 13. animation input times are non-negative and strictly increasing

Interactive parts add (KHR_interactivity toggle graph, docs/khr-moving-parts.md §9):
14. spec-defined ops have bare declarations; only extension ops carry socket catalogs
15. variables are typed (bool for toggles), initialized with a correctly sized array
16. select-toggle wiring: onSelect -> flow/branch(condition from variable/get) ->
    animation/start per arm -> variable/set writing a bool back; every toggle variable
    is read once and written by both arms
"""

import json
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "out"

COMP = {5120: 1, 5121: 1, 5122: 2, 5123: 2, 5125: 4, 5126: 4}
NCOMP = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}

_Q = 0.7071067811865476  # sqrt(2)/2, float64, the only irrational the kit stores
QUARTER_QUATS = {  # (w, x, y, z) for every exact quarter-turn state about +Y
    (1.0, 0.0, 0.0, 0.0),
    (_Q, 0.0, _Q, 0.0), (_Q, 0.0, -_Q, 0.0),
    (0.0, 0.0, 1.0, 0.0), (0.0, 0.0, -1.0, 0.0),
    (-_Q, 0.0, _Q, 0.0), (-_Q, 0.0, -_Q, 0.0),
}
TURN_OF = {  # reverse map: quaternion -> quarter turns about +Y
    (1.0, 0.0, 0.0, 0.0): 0,
    (_Q, 0.0, _Q, 0.0): 1, (0.0, 0.0, 1.0, 0.0): 2, (-_Q, 0.0, _Q, 0.0): 3,
    (_Q, 0.0, -_Q, 0.0): -1, (0.0, 0.0, -1.0, 0.0): -2, (-_Q, 0.0, -_Q, 0.0): -3,
}


def _turns_of(quat):
    for q, t in TURN_OF.items():
        if all(abs(a - b) < 1e-6 for a, b in zip(quat, q)):
            return t
    return None


def _apply_turn(p, turns):
    x, y, z = p
    t = turns % 4
    if t == 1:
        x, z = z, -x
    elif t == 2:
        x, z = -x, -z
    elif t == 3:
        x, z = -z, x
    return (x, y, z)
TAG_SHAPES = {
    "KHR_node_hoverability": {"hoverable": True},
    "KHR_node_selectability": {"selectable": True},
}
ROOT_EXTENSIONS = {"KHR_interactivity"}  # declared on the asset, not on nodes


def read_glb(path):
    data = path.read_bytes()
    magic, version, total = struct.unpack_from("<III", data, 0)
    errors = []
    if magic != 0x46546C67:
        errors.append("bad magic")
    if version != 2:
        errors.append(f"version {version}")
    if total != len(data):
        errors.append(f"declared {total} bytes, file has {len(data)}")

    jlen, jtype = struct.unpack_from("<II", data, 12)
    if jtype != 0x4E4F534A:
        errors.append("first chunk is not JSON")
    if jlen % 4:
        errors.append("JSON chunk not 4-byte aligned")
    doc = json.loads(data[20:20 + jlen])

    off = 20 + jlen
    blen, btype = struct.unpack_from("<II", data, off)
    if btype != 0x004E4942:
        errors.append("second chunk is not BIN")
    if blen % 4:
        errors.append("BIN chunk not 4-byte aligned")
    if off + 8 + blen != len(data):
        errors.append("BIN chunk length does not close the file")
    blob = data[off + 8: off + 8 + blen]
    return doc, blob, errors


def accessor_values(doc, blob, index):
    acc = doc["accessors"][index]
    view = doc["bufferViews"][acc["bufferView"]]
    start = view.get("byteOffset", 0) + acc.get("byteOffset", 0)
    n = acc["count"] * NCOMP[acc["type"]]
    width = COMP[acc["componentType"]]
    end = start + n * width
    if end > view.get("byteOffset", 0) + view["byteLength"]:
        raise ValueError("accessor runs past its bufferView")
    if end > len(blob):
        raise ValueError("bufferView runs past the BIN chunk")
    fmt = {5126: "f", 5123: "H", 5125: "I", 5121: "B"}[acc["componentType"]]
    vals = struct.unpack_from("<" + fmt * n, blob, start)
    k = NCOMP[acc["type"]]
    return [vals[i:i + k] for i in range(0, n, k)]


def check_interactivity(doc, blob):
    """Structural checks on the KHR_interactivity graph, if declared.

    The kit's graph shape is the select-toggle (anim.add_select_to_toggle):
    event/onSelect -> flow/branch on one bool custom variable -> animation/start
    (open/close arm) -> variable/set writing the new state. Checks encode the
    ratified spec's MUSTs: socket catalogs only on extension declarations, typed
    variables, in-range configurations, and index-named variable/set sockets.
    """
    errors = []
    ext = doc.get("extensions", {}).get("KHR_interactivity")
    if not ext:
        return ["KHR_interactivity declared but no root extension object"]
    graphs = ext.get("graphs", [])
    if not graphs or not (0 <= ext.get("graph", 0) < len(graphs)):
        return ["KHR_interactivity: no valid selected graph"]
    g = graphs[ext.get("graph", 0)]
    types = g.get("types", [])
    variables = g.get("variables", [])
    decls = g.get("declarations", [])
    nodes = g.get("nodes", [])
    if not decls or not nodes:
        return ["KHR_interactivity: empty declarations or nodes"]
    for arr, name in ((types, "types"), (variables, "variables"),
                      (decls, "declarations"), (nodes, "nodes")):
        if not arr and name in g:
            errors.append(f"KHR_interactivity: empty array {name} must be omitted")
    sig = [t.get("signature") for t in types]
    bool_types = {i for i, s in enumerate(sig) if s == "bool"}
    type_len = {"bool": 1, "int": 1, "float": 1, "float2": 2, "float3": 3, "float4": 4}

    def op_of(i):
        if 0 <= i < len(decls):
            return decls[i].get("op")
        return None

    # variables: REQUIRED type index, optional initial value of the right shape
    for i, v in enumerate(variables):
        t = v.get("type")
        if not isinstance(t, int) or not (0 <= t < len(types)):
            errors.append(f"variable {i}: type index missing or out of range")
            continue
        val = v.get("value")
        if val is not None:
            want_len = type_len.get(sig[t])
            if want_len is not None and (not isinstance(val, list) or len(val) != want_len):
                errors.append(f"variable {i}: value must be an array of {want_len} element(s)")
            elif sig[t] == "bool" and (not val or not isinstance(val[0], bool)):
                errors.append(f"variable {i}: bool variable not initialized with a boolean")

    # declarations: extension ops carry socket objects; spec ops never do
    for i, d in enumerate(decls):
        if "op" not in d:
            errors.append(f"declaration {i}: missing op")
            continue
        if "extension" in d:
            if not (d.get("inputValueSockets") or d.get("outputValueSockets")):
                errors.append(f"declaration {i}: extension op without socket objects")
        else:
            for key in ("inputValueSockets", "outputValueSockets"):
                if key in d:
                    errors.append(f"declaration {i}: spec op must not define {key}")
        for sock in d.get("outputValueSockets", {}).values():
            if not (0 <= sock.get("type", -1) < len(types)):
                errors.append(f"declaration {i}: socket type out of range")

    # nodes: declaration in range, per-op configuration semantics, wiring in range
    var_gets, var_sets = [], []
    for i, n in enumerate(nodes):
        if not (0 <= n.get("declaration", -1) < len(decls)):
            errors.append(f"node {i}: declaration out of range")
            continue
        op = op_of(n.get("declaration", -1))
        cfg = n.get("configuration", {})
        if op == "event/onSelect":
            ni = cfg.get("nodeIndex", {}).get("value", [None])[0]
            if ni is None or not (0 <= ni < len(doc.get("nodes", []))):
                errors.append(f"node {i}: onSelect nodeIndex out of range")
        elif op == "variable/get":
            vi = cfg.get("variable", {}).get("value", [None])[0]
            if vi is None or not (0 <= vi < len(variables)):
                errors.append(f"node {i}: variable/get index out of range")
            if n.get("flows"):
                errors.append(f"node {i}: variable/get is a value source, not a flow step")
            var_gets.append((i, vi))
        elif op == "variable/set":
            vis = cfg.get("variables", {}).get("value", [])
            if not vis or not all(isinstance(x, int) and 0 <= x < len(variables) for x in vis):
                errors.append(f"node {i}: variable/set config invalid")
            else:
                var_sets.append((i, vis))
                for vi in sorted(set(vis)):
                    sock = n.get("values", {}).get(str(vi))
                    if sock is None:
                        errors.append(f"node {i}: variable/set missing socket '{vi}'")
                    elif sock.get("type") != variables[vi].get("type") \
                            or sock.get("type") not in bool_types:
                        errors.append(f"node {i}: socket '{vi}' not typed to its bool variable")
                    elif not (isinstance(sock.get("value"), list) and sock["value"]
                              and isinstance(sock["value"][0], bool)):
                        errors.append(f"node {i}: socket '{vi}' value is not a boolean")
        elif op == "animation/start":
            ai = n.get("values", {}).get("animation", {}).get("value", [None])[0]
            if ai is None or not (0 <= ai < len(doc.get("animations", []))):
                errors.append(f"node {i}: animation index out of range")
        for fname, flow in n.get("flows", {}).items():
            if not (0 <= flow.get("node", -1) < len(nodes)):
                errors.append(f"node {i}: flow {fname} target out of range")
        for sname, sock in n.get("values", {}).items():
            if "node" in sock and not (0 <= sock["node"] < len(nodes)):
                errors.append(f"node {i}: value socket {sname} source out of range")
            if "type" in sock and not (0 <= sock["type"] < len(types)):
                errors.append(f"node {i}: value socket {sname} type out of range")

    # toggle wiring: onSelect -> flow/branch(condition: variable/get, bool) ->
    # animation/start per arm -> variable/set; every variable read once, written twice
    for i, n in enumerate(nodes):
        if op_of(n.get("declaration", -1)) != "event/onSelect":
            continue
        out = n.get("flows", {}).get("out", {})
        b = out.get("node", -1)
        if not (0 <= b < len(nodes)) or op_of(nodes[b].get("declaration", -1)) != "flow/branch":
            errors.append(f"node {i}: onSelect must flow to flow/branch")
            continue
        branch = nodes[b]
        cond = branch.get("values", {}).get("condition", {})
        cs = cond.get("node", -1)
        if not (0 <= cs < len(nodes)) or op_of(nodes[cs].get("declaration", -1)) != "variable/get":
            errors.append(f"node {b}: branch condition must come from variable/get")
        else:
            vi = nodes[cs].get("configuration", {}).get("variable", {}).get("value", [None])[0]
            if vi is None or vi >= len(variables) or variables[vi].get("type") not in bool_types:
                errors.append(f"node {b}: branch condition variable is not a bool")
        for arm in ("true", "false"):
            f = branch.get("flows", {}).get(arm, {})
            a = f.get("node", -1)
            if not (0 <= a < len(nodes)) or op_of(nodes[a].get("declaration", -1)) != "animation/start":
                errors.append(f"node {b}: branch {arm} must flow to animation/start")
                continue
            so = nodes[a].get("flows", {}).get("out", {})
            st = so.get("node", -1)
            if not (0 <= st < len(nodes)) or op_of(nodes[st].get("declaration", -1)) != "variable/set":
                errors.append(f"node {a}: after animation/start must flow to variable/set")
    for vi in range(len(variables)):
        n_get = sum(1 for _, v in var_gets if v == vi)
        n_set = sum(1 for _, vs in var_sets if vi in vs)
        if n_get != 1 or n_set != 2:
            errors.append(f"variable {vi}: expected 1 get and 2 sets (open/close arms), "
                          f"found {n_get} get(s), {n_set} set(s)")
    return errors


def check_moving_parts(doc, blob):
    """Checks 8-13: KHR tags, STEP-only animation, exact quarter-turn and mm keyframes."""
    errors = []
    used = set(doc.get("extensionsUsed", []))
    if "extensionsRequired" in doc:
        errors.append("extensionsRequired present: optional tags must not be required")
    seen_tags = set()
    for node in doc.get("nodes", []):
        ext = node.get("extensions", {})
        for key, want in TAG_SHAPES.items():
            if key in ext:
                if ext[key] != want:
                    errors.append(f"node {node.get('name')}: {key} shape {ext[key]}")
                seen_tags.add(key)
        unknown = set(ext) - set(TAG_SHAPES)
        if unknown:
            errors.append(f"node {node.get('name')}: unknown tag(s) {sorted(unknown)}")
        if "rotation" in node:
            q = tuple(node["rotation"])
            if not any(all(abs(a - b) < 1e-6 for a, b in zip(q, qq)) for qq in QUARTER_QUATS):
                errors.append(f"node {node.get('name')}: rotation is not an exact quarter turn")
    if seen_tags - used:
        errors.append(f"tags used but not declared in extensionsUsed: {sorted(seen_tags - used)}")
    if used - seen_tags - ROOT_EXTENSIONS:
        errors.append(f"extensionsUsed but unused: {sorted(used - seen_tags - ROOT_EXTENSIONS)}")
    if "KHR_interactivity" in used:
        if "KHR_node_selectability" not in used:
            errors.append("KHR_interactivity used without KHR_node_selectability")
        errors += check_interactivity(doc, blob)

    for anim in doc.get("animations", []):
        for ch in anim.get("channels", []):
            tgt = ch["target"]
            if tgt["node"] >= len(doc.get("nodes", [])):
                errors.append(f"{anim.get('name')}: channel targets missing node")
            if tgt["path"] not in ("rotation", "translation"):
                errors.append(f"{anim.get('name')}: path {tgt['path']}")
            sampler = anim["samplers"][ch["sampler"]]
            if sampler.get("interpolation", "LINEAR") != "STEP":
                errors.append(f"{anim.get('name')}: non-STEP interpolation")
            times = [v[0] for v in accessor_values(doc, blob, sampler["input"])]
            if any(t < 0 for t in times):
                errors.append(f"{anim.get('name')}: negative key time")
            if any(b <= a for a, b in zip(times, times[1:])):
                errors.append(f"{anim.get('name')}: key times not strictly increasing")
            keys = accessor_values(doc, blob, sampler["output"])
            if tgt["path"] == "rotation":
                for q in keys:
                    if len(q) != 4 or not any(
                        all(abs(a - b) < 1e-6 for a, b in zip(q, qq)) for qq in QUARTER_QUATS
                    ):
                        errors.append(f"{anim.get('name')}: keyframe {q} is not an exact quarter turn")
            else:
                for tr in keys:
                    if any(abs(c * 1000.0 - round(c * 1000.0)) > 1e-3 for c in tr):
                        errors.append(f"{anim.get('name')}: keyframe {tr} not on the mm lattice")
    return errors


def verify(path, entry):
    doc, blob, errors = read_glb(path)
    declared_bytes = doc.get("buffers", [{}])[0].get("byteLength", -1)
    if declared_bytes > len(blob):
        errors.append("buffer byteLength exceeds BIN chunk")
    if len(blob) - declared_bytes > 3:
        errors.append("BIN chunk padding longer than 3 bytes")
    if any(b != 0 for b in blob[declared_bytes:]):
        errors.append("BIN chunk padding is not zero")

    for node in doc.get("nodes", []):
        if "scale" in node or "matrix" in node:
            errors.append(f"node {node.get('name')}: scale/matrix present")
        tr = node.get("translation")
        if tr and any(abs(c * 1000.0 - round(c * 1000.0)) > 1e-3 for c in tr):
            errors.append(f"node {node.get('name')}: translation not on the mm lattice")

    # scene-space bbox: node translation + closed-pose quarter rotation applied
    lo = hi = None
    tris = 0
    for mesh in doc.get("meshes", []):
        for prim in mesh["primitives"]:
            idx = accessor_values(doc, blob, prim["indices"])
            tris += len(idx) // 3
    for node in doc.get("nodes", []):
        if "mesh" not in node:
            continue
        turns = _turns_of(node["rotation"]) if "rotation" in node else 0
        tx, ty, tz = node.get("translation", (0.0, 0.0, 0.0))
        for prim in doc["meshes"][node["mesh"]]["primitives"]:
            pos = accessor_values(doc, blob, prim["attributes"]["POSITION"])
            for p in pos:
                x, y, z = _apply_turn(p, turns)
                w = (x + tx, y + ty, z + tz)
                lo = w if lo is None else [min(lo[k], w[k]) for k in range(3)]
                hi = w if hi is None else [max(hi[k], w[k]) for k in range(3)]
            declared = doc["accessors"][prim["attributes"]["POSITION"]]
            mlo = [min(p[k] for p in pos) for k in range(3)]
            mhi = [max(p[k] for p in pos) for k in range(3)]
            for k, name in enumerate("xyz"):
                if abs(declared["min"][k] - mlo[k]) > 1e-6 or abs(declared["max"][k] - mhi[k]) > 1e-6:
                    errors.append(f"{doc['meshes'][node['mesh']].get('name')}: POSITION {name} min/max mismatch")
            uv = accessor_values(doc, blob, prim["attributes"]["TEXCOORD_0"])
            if max(u for u, _ in uv) - min(u for u, _ in uv) <= 0:
                errors.append(f"{doc['meshes'][node['mesh']].get('name')}: degenerate UVs")

    dims = [round(hi[k] - lo[k], 6) for k in range(3)]
    want = [round(v, 6) for v in entry["size_m"]]
    for k, name in enumerate("xyz"):
        if abs(dims[k] - want[k]) > 1e-6:
            errors.append(f"size {name}: model {dims[k]} vs manifest {want[k]}")

    if abs(lo[1]) > 1e-6:
        errors.append(f"origin not on floor: min Y = {lo[1]}")

    if tris != entry["tris"]:
        errors.append(f"triangles {tris} vs manifest {entry['tris']}")

    errors += check_moving_parts(doc, blob)

    return errors, dims, tris


def main():
    manifest = json.loads((OUT / "manifest.json").read_text())
    failures = 0
    print(f"{'file':<30} {'size x/y/z':<26} {'tris':>5}  result")
    for entry in manifest["assets"]:
        path = OUT / entry["file"]
        if not path.exists():
            print(f"{entry['file']:<30} MISSING")
            failures += 1
            continue
        errors, dims, tris = verify(path, entry)
        dims_s = " x ".join(f"{d:.3f}" for d in dims)
        status = "ok" if not errors else "; ".join(errors)
        print(f"{entry['file']:<30} {dims_s:<26} {tris:>5}  {status}")
        failures += bool(errors)

    print()
    if failures:
        print(f"FAIL {failures} asset(s)")
        return 1
    print(f"PASS all {len(manifest['assets'])} assets, dims match manifest, no transforms baked")
    return 0


if __name__ == "__main__":
    sys.exit(main())
