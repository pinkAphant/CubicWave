"""Moving parts: core glTF animations + KHR node tags, layered on kitlib.Gltf.

Motion model
------------
A moving part is its own node whose geometry is authored around its pivot:

  hinged leaf   pivot at the hinge edge, geometry extends +X from the pivot
                open = quarter turn(s) about Y — exact states only
  sliding part  pivot anywhere, open = integer-millimetre translation on one axis

Animations interpolate with STEP between exact poses, so a file can only rest at exact
states. No continuous slerp is ever authored, so there is no interpolation drift and no
accumulated rotation: the discrete answer to holonomy. Quarter-turn quaternions use exact
float64 values (1.0 and 0.7071067811865476 = sqrt(2)/2 rounded once).

Node tags
---------
Moving-part nodes carry KHR node extensions so an engine can discover what moves:

  KHR_node_hoverability   {"hoverable": true}
  KHR_node_selectability  {"selectable": true}

Both are declared in extensionsUsed and never in extensionsRequired, so any viewer that
does not know them still loads the file and renders the static pose. Schema shapes are
pinned against docs/khr-moving-parts.md (primary-source research receipt).

Select toggle
-------------
Each moving part owns one bool custom variable in the KHR_interactivity graph. Selecting
the part runs event/onSelect -> flow/branch on that variable: false plays the open
animation, true plays close; each arm writes the new state back via variable/set. All
three ops are spec-defined, so their declarations are bare {"op": ...} objects — socket
catalogs are only legal on extension-defined operations (spec, "Declarations").
"""

import json
import struct

from kitlib import Gltf

Q = 0.7071067811865476  # sqrt(2)/2 as float64, the only irrational we ever store

# exact quaternions for integer quarter turns about +Y: (cos, x, y, z)
_QUARTER = {
    0: (1.0, 0.0, 0.0, 0.0),
    1: (Q, 0.0, Q, 0.0),
    2: (0.0, 0.0, 1.0, 0.0),
    3: (-Q, 0.0, Q, 0.0),
    -1: (Q, 0.0, -Q, 0.0),
    -2: (0.0, 0.0, -1.0, 0.0),
    -3: (-Q, 0.0, -Q, 0.0),
}


def quarter_quat(turns):
    """Quaternion for `turns` quarter turns about +Y. Integer turns only."""
    if turns not in _QUARTER:
        raise ValueError(f"non-quarter turn requested: {turns}")
    return _QUARTER[turns]


def rotate_quarter(points, turns, pivot=(0.0, 0.0, 0.0)):
    """Exact quarter-turn rotation of points about a Y-axis pivot (for previews)."""
    px, py, pz = pivot
    out = []
    for x, y, z in points:
        x, z = x - px, z - pz
        t = turns % 4
        if t == 1:
            x, z = z, -x
        elif t == 2:
            x, z = -x, -z
        elif t == 3:
            x, z = -z, x
        out.append((x + px, y, z + pz))
    return out


class TaggedGltf(Gltf):
    """Gltf plus per-node KHR tags, STEP animations on exact poses, and a
    KHR_interactivity graph: selecting a moving part plays its animation."""

    def __init__(self, generator="cubicwave-kit/0.4"):
        super().__init__(generator)
        self.animations = []
        self.extensions_used = set()
        self.interactivity = {"types": [], "variables": [], "declarations": [], "nodes": []}
        self._itype = {}

    def _itype_index(self, signature):
        if signature not in self._itype:
            self._itype[signature] = len(self.interactivity["types"])
            self.interactivity["types"].append({"signature": signature})
        return self._itype[signature]

    def _decl_index(self, op):
        """Index of the declaration for a spec-defined op, appending it bare if needed.

        Spec-defined operations MUST NOT carry inputValueSockets/outputValueSockets;
        only extension-defined ones (event/onSelect) list their sockets.
        """
        for i, d in enumerate(self.interactivity["declarations"]):
            if d["op"] == op:
                return i
        self.interactivity["declarations"].append({"op": op})
        return len(self.interactivity["declarations"]) - 1

    def add_select_to_toggle(self, node_index, open_animation_index, close_animation_index,
                             end_time=1.0, initial=False):
        """Wire event/onSelect on `node_index` to a two-state toggle.

        One bool custom variable per moving part holds the state (initial = closed).
        Select -> flow/branch on variable/get: false arm plays `open_animation_index`,
        true arm plays `close_animation_index`; each arm then writes the opposite
        state with variable/set, so the next select takes the other path.

        Graph shape follows the ratified KHR_interactivity spec, pinned in
        docs/khr-moving-parts.md §9: flow/branch has input value `bool condition` and
        output flows `true`/`false`; variable/get takes `int variable` configuration;
        variable/set takes `int[] variables` and one input socket named by the decimal
        variable index; variables carry {"type": <bool index>, "value": [bool]}.
        """
        decls = self.interactivity["declarations"]
        if not decls:
            t_ref = self._itype_index("ref")
            t_int = self._itype_index("int")
            t_f3 = self._itype_index("float3")
            t_f = self._itype_index("float")
            decls.append({
                "op": "event/onSelect",
                "extension": "KHR_node_selectability",
                "outputValueSockets": {
                    "selectedNode": {"type": t_ref},
                    "controllerIndex": {"type": t_int},
                    "selectionPoint": {"type": t_f3},
                    "selectionRayOrigin": {"type": t_f3},
                    "event": {"type": t_ref},
                },
            })
            decls.append({"op": "animation/start"})
        d_select, d_start = 0, 1
        d_branch = self._decl_index("flow/branch")
        d_get = self._decl_index("variable/get")
        d_set = self._decl_index("variable/set")
        t_int = self._itype["int"]
        t_f = self._itype["float"]
        t_bool = self._itype_index("bool")

        var = len(self.interactivity["variables"])
        self.interactivity["variables"].append({"type": t_bool, "value": [bool(initial)]})

        nodes = self.interactivity["nodes"]
        n = len(nodes)
        # layout: n select, n+1 get, n+2 branch, n+3 start open, n+4 start close,
        #         n+5 set open(true), n+6 set close(false)
        nodes.append({
            "declaration": d_select,
            "configuration": {"nodeIndex": {"value": [node_index]}},
            "flows": {"out": {"node": n + 2, "socket": "in"}},
        })
        nodes.append({
            "declaration": d_get,
            "configuration": {"variable": {"value": [var]}},
        })
        nodes.append({
            "declaration": d_branch,
            "values": {"condition": {"node": n + 1, "socket": "value"}},
            "flows": {"true": {"node": n + 4, "socket": "in"},
                 "false": {"node": n + 3, "socket": "in"}},
        })
        for anim_index, set_node in ((open_animation_index, n + 5),
                                     (close_animation_index, n + 6)):
            nodes.append({
                "declaration": d_start,
                "values": {
                    "animation": {"type": t_int, "value": [anim_index]},
                    "startTime": {"type": t_f, "value": [0.0]},
                    "endTime": {"type": t_f, "value": [float(end_time)]},
                    "speed": {"type": t_f, "value": [1.0]},
                },
                "flows": {"out": {"node": set_node, "socket": "in"}},
            })
        for state in (True, False):
            nodes.append({
                "declaration": d_set,
                "configuration": {"variables": {"value": [var]}},
                "values": {str(var): {"type": t_bool, "value": [state]}},
            })
        self.extensions_used.add("KHR_interactivity")

    # -- nodes with tags ----------------------------------------------------
    def add_moving_node(self, name, mesh, translation=(0.0, 0.0, 0.0),
                        rotation_turns=0, tags=("hoverable", "selectable")):
        """Add a node for a moving part. rotation_turns is its CLOSED-pose quarter turns."""
        node = {
            "name": name,
            "mesh": mesh,
            "translation": [round(t, 6) for t in translation],
        }
        if rotation_turns:
            q = quarter_quat(rotation_turns)
            node["rotation"] = list(q)
        if tags:
            ext = {}
            if "hoverable" in tags:
                ext["KHR_node_hoverability"] = {"hoverable": True}
            if "selectable" in tags:
                ext["KHR_node_selectability"] = {"selectable": True}
            node["extensions"] = ext
            self.extensions_used.update(ext.keys())
        self.nodes.append(node)
        self.root.append(len(self.nodes) - 1)
        return len(self.nodes) - 1

    def add_static_node(self, name, mesh, translation=(0.0, 0.0, 0.0)):
        self.nodes.append({"name": name, "mesh": mesh,
                           "translation": [round(t, 6) for t in translation]})
        self.root.append(len(self.nodes) - 1)
        return len(self.nodes) - 1

    # -- animations ---------------------------------------------------------
    def add_step_animation(self, name, node_index, path, keys):
        """STEP animation on one node. path: 'rotation' | 'translation'.

        keys: [(time_seconds, value)] — rotation value is an integer quarter-turn count,
        translation value is a 3-tuple in metres. Keys are exact poses; STEP means the
        node only ever rests at them.
        """
        times = [float(t) for t, _ in keys]
        if path == "rotation":
            data = [quarter_quat(k) for _, k in keys]
            atype, comp = "VEC4", 4
        elif path == "translation":
            data = [tuple(k) for _, k in keys]
            atype, comp = "VEC3", 3
        else:
            raise ValueError(path)

        tbytes = struct.pack("<%df" % len(times), *times)
        vbytes = b"".join(struct.pack("<%df" % comp, *v) for v in data)
        # no target on animation bufferViews: they are not vertex/index data, and a
        # declared vertex-buffer target on keyframe data is a validation error
        vt = self._view(tbytes)
        vv = self._view(vbytes)
        at = self._accessor(vt, "f32", len(times), "SCALAR",
                            {"min": [min(times)], "max": [max(times)]})
        flat = [c for v in data for c in v]
        av = self._accessor(vv, "f32", len(data), atype,
                            {"min": [min(flat[i::comp]) for i in range(comp)],
                             "max": [max(flat[i::comp]) for i in range(comp)]})
        self.animations.append({
            "name": name,
            "channels": [{"sampler": 0, "target": {"node": node_index, "path": path}}],
            "samplers": [{"input": at, "output": av, "interpolation": "STEP"}],
        })
        return len(self.animations) - 1

    # -- output -------------------------------------------------------------
    def write(self, path):
        doc = {
            "asset": {"version": "2.0", "generator": self.generator},
            "scene": 0,
            "scenes": [{"name": "kit", "nodes": self.root}],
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
        if "KHR_interactivity" in self.extensions_used:
            graph = {k: v for k, v in self.interactivity.items() if v}
            doc["extensions"] = {"KHR_interactivity": {"graph": 0, "graphs": [graph]}}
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
