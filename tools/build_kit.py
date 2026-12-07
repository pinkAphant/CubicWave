"""Build the CubicWave modular kit.

Run:  python3 tools/build_kit.py
Out:  out/*.glb, out/textures/grid_512.png, out/manifest.json, preview/*.png

Hard numbers, not options:
  module          3.000 m
  paper sheet     0.004 m
  standard wall   0.200 m
  masonry wall    0.100 - 0.300 m, quantised to 5 mm
  single door     0.900 x 2.100 m
  double door     1.800 x 2.100 m
  door leaf       0.060 m
  UV density      1 uv unit = 1.000 m; texture tile 512 px per metre

All placement is integer millimetres and quarter turns about Y. No quaternions are stored.
"""

import io
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from kitlib import Gltf, _Rng, box, graph_paper, merge, render, triangular_panel  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "out"
PREVIEW = ROOT / "preview"

MODULE = 3.0
THIN = 0.004
SOLID = 0.200
DOOR_W, DOOR_H = 0.900, 2.100
LEAF = 0.060
TEX_PX = 512


# --------------------------------------------------------------------------- geometry


def _cuts(lo, hi, step, phase, eps=1e-6):
    cuts = []
    pos = lo
    first = True
    while True:
        pos = lo + phase if first else pos + step
        first = False
        if pos >= hi - eps:
            break
        if pos > lo + eps:
            cuts.append(round(pos, 3))
    return cuts


def cobble_wall(width=MODULE, height=MODULE, tmin=0.100, tmax=0.300, seed=67):
    """Rough masonry: every stone is its own slab, thickness 100-300 mm.

    Rows are partitioned independently, so vertical joints stagger and the wall keeps
    zero gaps without any mortar geometry.
    """
    rnd = _Rng(seed)
    geoms = []
    y = 0.0
    heights = [0.300, 0.340, 0.380, 0.420, 0.460]
    while y < height - 1e-6:
        h = min(heights[rnd.next_int(len(heights))], round(height - y, 3))
        n = 4 + rnd.next_int(5)
        weights = [0.55 + rnd.next_int(90) / 100.0 for _ in range(n)]
        total = sum(weights)
        x = -width / 2
        for i, w in enumerate(weights):
            nx = round(width / 2, 3) if i == n - 1 else round(x + width * w / total, 3)
            t = tmin + (tmax - tmin) * (rnd.next_int(41) / 40.0)
            t = min(tmax, max(tmin, round(t / 0.005) * 0.005))
            geoms.append(box(x, nx, y, y + h, -t / 2, t / 2))
            x = nx
        y = round(y + h, 3)
    return merge(*geoms)


def ashlar_wall(width=MODULE, height=MODULE, t=0.250, jitter=0.020, seed=11):
    """Castle courses: 375 mm courses, 750 mm blocks, half-block offset on alternate rows."""
    rnd = _Rng(seed)
    geoms = []
    course, block = 0.375, 0.750
    row = 0
    y = 0.0
    while y < height - 1e-6:
        y1 = min(y + course, height)
        phase = block / 2 if row % 2 else 0.0
        cuts = _cuts(-width / 2, width / 2, block, phase)
        edges = [-width / 2] + cuts + [width / 2]
        for a, b in zip(edges, edges[1:]):
            tt = t + (rnd.next_int(9) - 4) / 4.0 * jitter
            tt = round(min(t + jitter, max(t - jitter, tt)) / 0.005) * 0.005
            geoms.append(box(a, b, y, y1, -tt / 2, tt / 2))
        y = round(y1, 3)
        row += 1
    return merge(*geoms)


def door_frame(width=MODULE, height=MODULE, opening=(DOOR_W, DOOR_H), t=SOLID):
    ow, oh = opening
    x0, x1 = -ow / 2, ow / 2
    return merge(
        box(-width / 2, x0, 0.0, height, -t / 2, t / 2),
        box(x1, width / 2, 0.0, height, -t / 2, t / 2),
        box(x0, x1, oh, height, -t / 2, t / 2),
    )


def door_leaf(w, h, t=LEAF, planks=5):
    """Plank leaf: alternated plank depth gives relief without a smoothing pass."""
    pw = w / planks
    geoms = []
    for i in range(planks):
        x0 = -w / 2 + i * pw
        dz = 0.004 if i % 2 else -0.004
        half = t / 2 - 0.004
        geoms.append(box(x0, x0 + pw, 0.0, h, dz - half, dz + half))
    for yc in (0.450, 1.550):  # iron bands
        geoms.append(box(-w / 2, w / 2, yc - 0.050, yc + 0.050, -0.037, 0.037))
    geoms.append(box(w / 2 - 0.170, w / 2 - 0.130, 1.030, 1.070, 0.030, 0.098))  # handle
    return merge(*geoms)


def door_double(width=1.800, h=DOOR_H):
    half = width / 2
    left = door_leaf(half, h, planks=3)
    right = _shift(door_leaf(half, h, planks=3), half, 0.0, 0.0)
    return merge(left, right)


def _shift(geom, dx=0.0, dy=0.0, dz=0.0):
    out = {"pos": [], "nrm": list(geom["nrm"]), "uv": list(geom["uv"]),
           "idx": list(geom["idx"]), "faces": []}
    out["pos"] = [(round(p[0] + dx, 6), round(p[1] + dy, 6), round(p[2] + dz, 6)) for p in geom["pos"]]
    out["faces"] = [
        {"p": tuple((p[0] + dx, p[1] + dy, p[2] + dz) for p in f["p"]), "n": f["n"]}
        for f in geom["faces"]
    ]
    return out


def wall_x(width=MODULE, thickness=SOLID, height=MODULE):
    """Wall spanning X, facing +Z."""
    return box(-width / 2, width / 2, 0.0, height, -thickness / 2, thickness / 2)


def wall_z(width=MODULE, thickness=SOLID, height=MODULE):
    """Wall spanning Z, facing +X."""
    return box(-thickness / 2, thickness / 2, 0.0, height, -width / 2, width / 2)


# --------------------------------------------------------------------------- export


def export(name, geom, png, path, material="grid_paper", extra_nodes=None):
    g = Gltf()
    tex = g.add_texture(png)
    mat = g.add_material(material, tex)
    mesh = g.add_mesh(name, geom, mat)
    g.add_node(name, mesh)
    for i, (nname, ngeom, dx) in enumerate(extra_nodes or []):
        m = g.add_mesh(nname, ngeom, mat)
        g.add_node(nname, m, (dx, 0.0, 0.0))
    return g.write(str(path))


def item(geom, rgba, grid=0.25, at=(0.0, 0.0, 0.0)):
    moved = _shift(geom, *at)
    return {"faces": moved["faces"], "rgba": rgba, "grid": grid}


def main():
    OUT.mkdir(exist_ok=True)
    PREVIEW.mkdir(exist_ok=True)
    (OUT / "textures").mkdir(exist_ok=True)

    img = graph_paper(TEX_PX, metres=1.0, minor=0.25, seed=67)
    tex_path = OUT / "textures" / "grid_512.png"
    img.save(tex_path, optimize=True)
    buf = io.BytesIO()
    img.save(buf, "PNG", optimize=True)
    png = buf.getvalue()

    assets = []

    def emit(fname, kind, geom, size_m, grid=0.25, extra=None):
        path = OUT / fname
        nbytes = export(fname.split(".")[0], geom, png, path, extra_nodes=extra)
        assets.append({"file": fname, "kind": kind, "size_m": size_m, "bytes": nbytes,
                       "grid_m": grid, "tris": len(geom["idx"]) // 3})
        return geom

    paper = emit("wall_paper_3x3x4mm.glb", "placeholder-panel", wall_x(thickness=THIN),
                 [3.0, 3.0, 0.004])
    solid = emit("wall_solid_3x3x200mm.glb", "standard-wall", wall_x(),
                 [3.0, 3.0, 0.200])
    tri = emit("panel_tri_3m_x4mm.glb", "placeholder-triangle",
               triangular_panel(MODULE, -THIN / 2, THIN / 2), [3.0, 2.598076, 0.004])
    cobble = emit("wall_cobble_3x3_var.glb", "masonry-cobble",
                  cobble_wall(), [3.0, 3.0, 0.300])
    ashlar = emit("wall_ashlar_3x3_var.glb", "masonry-ashlar",
                  ashlar_wall(), [3.0, 3.0, 0.270])
    f1 = emit("frame_single_900x2100.glb", "door-frame-single",
              door_frame(opening=(DOOR_W, DOOR_H)), [3.0, 3.0, 0.200])
    f2 = emit("frame_double_1800x2100.glb", "door-frame-double",
              door_frame(opening=(1.800, DOOR_H)), [3.0, 3.0, 0.200])
    d1 = emit("door_single_900x2100.glb", "door-leaf-single",
              door_leaf(DOOR_W, DOOR_H), [0.900, 2.100, 0.135])
    d2 = emit("door_double_1800x2100.glb", "door-leaf-double",
              door_double(), [1.800, 2.100, 0.135])

    light, dark = (238, 232, 219, 255), (214, 206, 191, 255)
    stone = (206, 199, 186, 255)

    # preview: masonry pair
    render([item(cobble, stone, at=(-1.60, 0.0, 0.0)), item(ashlar, light, at=(1.60, 0.0, 0.0))],
           str(PREVIEW / "kit_step2_masonry.png"),
           az=-26.0, el=12.0, dist=11.0, target=(0.0, 1.4, 0.0),
           title="masonry  cobble 0.100-0.300 m   ashlar 0.250 m")

    # preview: door assembly, frame + leaf
    render([item(f1, light), item(d1, dark),
            item(f2, light, at=(3.30, 0.0, 0.0)), item(_shift(d2, 3.30, 0.0, 0.0), dark)],
           str(PREVIEW / "kit_step3_doors.png"),
           az=-24.0, el=10.0, dist=13.5, target=(1.6, 1.35, 0.0),
           title="door sets  single 0.900  double 1.800  head 2.100")

    # preview + check: three-sided bay. Butt joints, not mitres: full walls span X,
    # side walls span Z from -1.3 to 1.3, so outer faces land on +-1.5 with no overlap.
    side = MODULE - 2 * SOLID
    room = [
        item(wall_x(thickness=SOLID), light, at=(0.0, 0.0, -1.4)),
        item(wall_z(width=side, thickness=SOLID), stone, at=(-1.4, 0.0, 0.0)),
        item(wall_z(width=side, thickness=SOLID), stone, at=(1.4, 0.0, 0.0)),
    ]
    render(room, str(PREVIEW / "kit_room.png"), az=-38.0, el=22.0, dist=12.0,
           target=(0.0, 1.1, 0.0), title="butt-joint bay  3.000 m, walls 0.200 m, no gaps")

    manifest = {
        "generator": "tools/build_kit.py",
        "units": "metres",
        "convention": {"up": "+Y", "facing": "+Z", "origin": "Y=0 floor",
                       "lattice_mm": 1, "rotations": "quarter turns about Y only"},
        "module_m": MODULE,
        "texture": {"file": "textures/grid_512.png", "px": TEX_PX, "covers_m": 1.0,
                    "minor_m": 0.25},
        "assets": assets,
    }
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")

    width = max(len(a["file"]) for a in assets)
    for a in assets:
        print(f"{a['file']:<{width}}  {a['bytes']:>7} B  {a['tris']:>5} tris  {a['kind']}")
    print(f"{'textures/grid_512.png':<{width}}  {tex_path.stat().st_size:>7} B  texture")
    print("preview/ kit_step2_masonry.png  kit_step3_doors.png  kit_room.png")


if __name__ == "__main__":
    main()
