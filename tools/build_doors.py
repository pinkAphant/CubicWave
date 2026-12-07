"""Build the moving door set: KHR-tagged parts, STEP animations, exact poses.

Run:  python3 tools/build_doors.py   (after tools/build_kit.py)
Out:  5 new .glb files in out/, previews, manifest entries appended to out/manifest.json

Every moving part is its own node:
  - hinged leaves: geometry authored at the hinge pivot, closed pose is identity (left) or
    a half turn (right), open pose is one quarter turn — all exact states
  - portcullis grid: pure +Y translation, 1.950 m rise, integer millimetres

Tags: KHR_node_hoverability + KHR_node_selectability on every moving node (ratified
extension; shapes pinned in docs/khr-moving-parts.md). Declared in extensionsUsed only,
so viewers that ignore them still load the file.

Select toggles: each moving part owns one bool custom variable in the KHR_interactivity
graph; selecting it branches on the variable and plays open or close, then writes the new
state back (anim.add_select_to_toggle, shapes pinned in docs/khr-moving-parts.md §9).

Animations interpolate with STEP, so a part can only rest at its authored exact states.
"""

import io
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from anim import TaggedGltf, rotate_quarter  # noqa: E402
from build_kit import DOOR_H, DOOR_W, OUT, PREVIEW, ROOT, _shift, door_frame  # noqa: E402
from doors_extra import (arch_head, arch_jambs, barn_leaf, gate_housing,  # noqa: E402
                         gate_leaf, leaf_pivot, portcullis)
from kitlib import box, graph_paper, merge, render  # noqa: E402

RAISE = 1.950  # portcullis travel: bottom edge clears the 2.100 head, enters the slot


def scene_bbox(parts):
    """Closed-pose scene bbox: quarter-turn rotate about origin, then translate."""
    lo = hi = None
    for geom, turns, (tx, ty, tz) in parts:
        pts = rotate_quarter(geom["pos"], turns)
        pts = ((p[0] + tx, p[1] + ty, p[2] + tz) for p in pts)
        for w in pts:
            lo = w if lo is None else [min(lo[k], w[k]) for k in range(3)]
            hi = w if hi is None else [max(hi[k], w[k]) for k in range(3)]
    return [round(hi[k] - lo[k], 6) for k in range(3)]


def export(fname, kind, png, statics=(), movings=(), anims=(), interactive=()):
    """statics/movings: (name, geom, turns, translation). anims: (name, node, path, keys).
    interactive: (node name, open animation, close animation) — select toggles the part
    between its two exact poses."""
    g = TaggedGltf()
    tex = g.add_texture(png)
    mat = g.add_material("grid_paper", tex)
    parts = []
    nodes = {}
    for name, geom, turns, tr in statics:
        m = g.add_mesh(name, geom, mat)
        g.add_static_node(name, m, tr)
        parts.append((geom, turns, tr))
    for name, geom, turns, tr in movings:
        m = g.add_mesh(name, geom, mat)
        nodes[name] = g.add_moving_node(name, m, translation=tr, rotation_turns=turns)
        parts.append((geom, turns, tr))
    anim_index = {}
    for i, (aname, node_name, path, keys) in enumerate(anims):
        g.add_step_animation(aname, nodes[node_name], path, keys)
        anim_index[aname] = i
    for node_name, open_a, close_a in interactive:
        g.add_select_to_toggle(nodes[node_name], anim_index[open_a], anim_index[close_a])
    size = g.write(str(OUT / fname))
    tris = sum(len(gm["idx"]) // 3 for gm, _, _ in parts)
    return {"file": fname, "kind": kind, "size_m": scene_bbox(parts),
            "bytes": size, "grid_m": 0.25, "tris": tris, "moving": True}


def posed(geom, turns=0, pivot=(0.0, 0.0, 0.0), lift=0.0, rgba=None, grid=0.25):
    """Preview item: world-space faces for a part in a given exact pose."""
    faces = []
    for f in geom["faces"]:
        pts = rotate_quarter(list(f["p"]), turns, pivot)
        pts = [(p[0], p[1] + lift, p[2]) for p in pts]
        n = rotate_quarter([f["n"]], turns)[0]
        faces.append({"p": tuple(pts), "n": n})
    return {"faces": faces, "rgba": rgba or (238, 232, 219, 255), "grid": grid}


def main():
    OUT.mkdir(exist_ok=True)
    PREVIEW.mkdir(exist_ok=True)

    img = graph_paper(512, metres=1.0, minor=0.25, seed=67)
    buf = io.BytesIO()
    img.save(buf, "PNG", optimize=True)
    png = buf.getvalue()

    light, dark = (238, 232, 219, 255), (214, 206, 191, 255)
    leaf_g, leaf_r = leaf_pivot(), leaf_pivot()
    barn_l, barn_r = barn_leaf(), barn_leaf()
    gate_l, gate_r = gate_leaf(), gate_leaf()
    grid, housing = portcullis(), gate_housing()
    archwall = merge(_shift(arch_head(), 0.0, 1.650, 0.0), arch_jambs())

    L, R = (-DOOR_W / 2 - 0.000, 0.0, 0.0), (DOOR_W / 2, 0.0, 0.0)  # unused clarity guard
    PL = (-0.900, 0.0, 0.0)   # left hinge pivot (double-width openings)
    PR = (0.900, 0.0, 0.0)    # right hinge pivot
    PS = (-0.450, 0.0, 0.0)   # single-door hinge pivot

    assets = [
        export("door_hinged_single_900x2100.glb", "door-hinged-single", png,
               statics=[("frame", door_frame(opening=(DOOR_W, DOOR_H)), 0, (0, 0, 0))],
               movings=[("leaf_left", leaf_g, 0, PS)],
               anims=[("open", "leaf_left", "rotation", [(0.0, 0), (1.0, 1)]),
                      ("close", "leaf_left", "rotation", [(0.0, 1), (1.0, 0)])],
               interactive=[("leaf_left", "open", "close")]),
        export("door_hinged_double_1800x2100.glb", "door-hinged-double", png,
               statics=[("frame", door_frame(opening=(1.800, DOOR_H)), 0, (0, 0, 0))],
               movings=[("leaf_left", leaf_g, 0, PL), ("leaf_right", leaf_r, 2, PR)],
               anims=[("open_left", "leaf_left", "rotation", [(0.0, 0), (1.0, 1)]),
                      ("close_left", "leaf_left", "rotation", [(0.0, 1), (1.0, 0)]),
                      ("open_right", "leaf_right", "rotation", [(0.0, 2), (1.0, 1)]),
                      ("close_right", "leaf_right", "rotation", [(0.0, 1), (1.0, 2)])],
               interactive=[("leaf_left", "open_left", "close_left"),
                            ("leaf_right", "open_right", "close_right")]),
        export("door_barn_1800x2100.glb", "door-barn-double", png,
               statics=[("frame", door_frame(opening=(1.800, DOOR_H)), 0, (0, 0, 0))],
               movings=[("leaf_left", barn_l, 0, PL), ("leaf_right", barn_r, 2, PR)],
               anims=[("open_left", "leaf_left", "rotation", [(0.0, 0), (1.0, 1)]),
                      ("close_left", "leaf_left", "rotation", [(0.0, 1), (1.0, 0)]),
                      ("open_right", "leaf_right", "rotation", [(0.0, 2), (1.0, 1)]),
                      ("close_right", "leaf_right", "rotation", [(0.0, 1), (1.0, 2)])],
               interactive=[("leaf_left", "open_left", "close_left"),
                            ("leaf_right", "open_right", "close_right")]),
        export("gate_portcullis_900x2100.glb", "gate-portcullis", png,
               statics=[("housing", housing, 0, (0, 0, 0))],
               movings=[("grid", grid, 0, (0, 0, 0))],
               anims=[("raise", "grid", "translation",
                       [(0.0, (0.0, 0.0, 0.0)), (1.0, (0.0, RAISE, 0.0))]),
                      ("lower", "grid", "translation",
                       [(0.0, (0.0, RAISE, 0.0)), (1.0, (0.0, 0.0, 0.0))])],
               interactive=[("grid", "raise", "lower")]),
        export("gate_arch_1900x2100.glb", "gate-arch-double", png,
               statics=[("arch", archwall, 0, (0, 0, 0))],
               movings=[("leaf_left", gate_l, 0, PL), ("leaf_right", gate_r, 2, PR)],
               anims=[("open_left", "leaf_left", "rotation", [(0.0, 0), (1.0, 1)]),
                      ("close_left", "leaf_left", "rotation", [(0.0, 1), (1.0, 0)]),
                      ("open_right", "leaf_right", "rotation", [(0.0, 2), (1.0, 1)]),
                      ("close_right", "leaf_right", "rotation", [(0.0, 1), (1.0, 2)])],
               interactive=[("leaf_left", "open_left", "close_left"),
                            ("leaf_right", "open_right", "close_right")]),
    ]

    # ---- previews: exact poses, one leaf open per hinged piece, grid half-raised ----
    frame_d = door_frame(opening=(1.800, DOOR_H))
    render([posed(frame_d, rgba=light),
            posed(leaf_g, 0, PL, rgba=dark),
            posed(leaf_r, 1, PR, rgba=dark)],
           str(PREVIEW / "doors_hinged.png"), az=-24.0, el=10.0, dist=12.5,
           target=(0.0, 1.35, 0.0), title="hinged double  left closed / right open 90 deg")
    render([posed(housing, rgba=light), posed(grid, 0, (0, 0, 0), lift=0.900, rgba=dark)],
           str(PREVIEW / "doors_portcullis.png"), az=-26.0, el=12.0, dist=10.5,
           target=(0.0, 1.5, 0.0),
           title=f"portcullis  slot 0.060 m, grid 0.060 m, travel {RAISE:.3f} m")
    render([posed(archwall, rgba=light),
            posed(gate_l, 0, PL, rgba=dark),
            posed(gate_r, 1, PR, rgba=dark)],
           str(PREVIEW / "doors_arch.png"), az=-24.0, el=10.0, dist=12.0,
           target=(0.0, 1.2, 0.0), title="stepped arch gate  right leaf open 90 deg")

    manifest_path = OUT / "manifest.json"
    manifest = json.loads(manifest_path.read_text())
    names = {a["file"] for a in assets}
    manifest["assets"] = [a for a in manifest["assets"] if a["file"] not in names]
    manifest["assets"].extend(assets)
    manifest["moving_parts"] = {
        "tags": ["KHR_node_hoverability", "KHR_node_selectability"],
        "interpolation": "STEP",
        "poses": "exact quarter turns about Y / integer-mm translation",
        "select": "toggle: one bool custom variable + flow/branch per moving part",
    }
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")

    width = max(len(a["file"]) for a in assets)
    for a in assets:
        print(f"{a['file']:<{width}}  {a['bytes']:>7} B  {a['tris']:>5} tris  "
              f"{' x '.join(f'{d:.3f}' for d in a['size_m'])}")
    print("previews: doors_hinged.png  doors_portcullis.png  doors_arch.png")


if __name__ == "__main__":
    main()
