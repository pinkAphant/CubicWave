"""Door-family geometries: pivot-authored leaves, portcullis, stepped arch, barn bracing.

Conventions: metres; +Y up; +Z faces the operator; Y=0 floor; exact integer millimetres.
Every hinged leaf is authored with its hinge pivot at the LOCAL ORIGIN, geometry extending
+X — so a node can place the pivot and quarter-turn the leaf exactly.

Flat axis-aligned boxes only. Diagonals are stepped (corbelled) runs of boxes, never
rotated geometry: chosen edges, every number exact.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from kitlib import box, merge  # noqa: E402


def leaf_pivot(w=0.900, h=2.100, t=0.060, planks=5):
    """Plank door leaf, hinge at local origin, extends +X. Iron bands + handle."""
    pw = w / planks
    geoms = []
    for i in range(planks):
        x0 = i * pw
        dz = 0.004 if i % 2 else -0.004
        half = t / 2 - 0.004
        geoms.append(box(x0, x0 + pw, 0.0, h, dz - half, dz + half))
    for yc in (0.450, 1.550):  # iron bands
        geoms.append(box(0.0, w, yc - 0.050, yc + 0.050, -0.037, 0.037))
    geoms.append(box(w - 0.170, w - 0.130, 1.030, 1.070, 0.030, 0.098))  # handle
    return merge(*geoms)


def gate_leaf(w=0.900, h=1.650, t=0.060, planks=4):
    """Plain gate leaf under the arch: planks + one mid band, no handle."""
    pw = w / planks
    geoms = []
    for i in range(planks):
        x0 = i * pw
        dz = 0.004 if i % 2 else -0.004
        half = t / 2 - 0.004
        geoms.append(box(x0, x0 + pw, 0.0, h, dz - half, dz + half))
    yc = h / 2
    geoms.append(box(0.0, w, yc - 0.050, yc + 0.050, -0.037, 0.037))
    return merge(*geoms)


def barn_leaf(w=0.900, h=2.100, t=0.060, planks=4):
    """Barn leaf: vertical planks, hinge stile, rails, stepped Z-brace on the front face."""
    pw = w / planks
    geoms = []
    for i in range(planks):
        x0 = i * pw
        dz = 0.004 if i % 2 else -0.004
        half = t / 2 - 0.004
        geoms.append(box(x0, x0 + pw, 0.0, h, dz - half, dz + half))
    # hinge stile and rails, slightly proud on the front face
    geoms.append(box(0.0, 0.090, 0.0, h, 0.010, 0.037))
    geoms.append(box(0.0, w, 0.030, 0.090, 0.010, 0.037))
    geoms.append(box(0.0, w, h - 0.090, h - 0.030, 0.010, 0.037))
    # stepped diagonal from hinge-bottom to free-top: corbelled run, exact mm
    steps = 24
    y0, y1 = 0.090, h - 0.090
    x0, x1 = 0.090, w - 0.030
    sy = (y1 - y0) / steps
    sx = (x1 - x0) / steps
    for i in range(steps):
        ya = round(y0 + i * sy, 3)
        yb = round(y0 + (i + 1) * sy, 3)
        xa = round(x0 + i * sx, 3)
        xb = round(x0 + (i + 1) * sx, 3)
        geoms.append(box(xa, xb, ya, yb, 0.010, 0.037))
    return merge(*geoms)


def portcullis(w=0.900, h=2.100, bar=0.040, pitch=0.150, t=0.060):
    """Sliding grid: vertical bars on `pitch` centres + three rails. Slides on +Y only."""
    geoms = []
    n = int(round(w / pitch))
    for i in range(n):
        cx = -w / 2 + pitch * (i + 0.5)
        geoms.append(box(cx - bar / 2, cx + bar / 2, 0.0, h, -t / 2, t / 2))
    for yc in (0.150, h / 2, h - 0.150):
        geoms.append(box(-w / 2, w / 2, yc - 0.030, yc + 0.030, -t / 2, t / 2))
    return merge(*geoms)


def gate_housing(w=0.900, h=2.100, post=0.100, t=0.200, head=0.150):
    """Static housing: two posts and a slotted head beam.

    The head is two cheeks (z 0.030..0.100 each side) leaving a 0.060 slot — the grid
    (thickness 0.060) rises through it exactly, mm for mm, into the masonry above.
    """
    return merge(
        box(-w / 2 - post, -w / 2, 0.0, h + head, -t / 2, t / 2),
        box(w / 2, w / 2 + post, 0.0, h + head, -t / 2, t / 2),
        box(-w / 2 - post, w / 2 + post, h, h + head, 0.030, t / 2),
        box(-w / 2 - post, w / 2 + post, h, h + head, -t / 2, -0.030),
    )


def arch_head(w=1.800, rise=0.450, course=0.075, margin=0.050, t=0.150):
    """Stepped (corbelled) semicircular arch, courses `course` high, inner radius w/2.

    Authored with the springing line at local y=0; place the node at the top of the jambs.
    """
    r = w / 2
    geoms = []
    n = int(round(rise / course))
    for i in range(n):
        y0 = round(i * course, 3)
        y1 = round((i + 1) * course, 3)
        ymid = (y0 + y1) / 2
        inner = round(max(0.0, (r * r - ymid * ymid) ** 0.5), 3)
        outer = round(r + margin, 3)
        geoms.append(box(-outer, -inner, y0, y1, -t / 2, t / 2))
        geoms.append(box(inner, outer, y0, y1, -t / 2, t / 2))
    return merge(*geoms)


def arch_jambs(w=1.800, jamb_h=1.650, margin=0.050, t=0.150):
    """Side jambs under the arch, same depth as the arch head."""
    r = w / 2
    outer = round(r + margin, 3)
    return merge(
        box(-outer, -r, 0.0, jamb_h, -t / 2, t / 2),
        box(r, outer, 0.0, jamb_h, -t / 2, t / 2),
    )


# --------------------------------------------------------------------------- self-test

TARGETS = {
    # name: (expected X, Y, Z envelope of the authored geometry, exact)
    "leaf_pivot": (0.900, 2.100, 0.135),
    "gate_leaf": (0.900, 1.650, 0.074),
    "barn_leaf": (0.900, 2.100, 0.067),  # planks alternate ±4 mm: extreme ±0.030, braces proud at 0.037
    "portcullis": (0.900, 2.100, 0.060),
    "gate_housing": (1.100, 2.250, 0.200),
    "arch_head": (1.900, 0.450, 0.150),
    "arch_jambs": (1.900, 1.650, 0.150),
}


def bbox(geom):
    xs = [p[0] for p in geom["pos"]]
    ys = [p[1] for p in geom["pos"]]
    zs = [p[2] for p in geom["pos"]]
    return (max(xs) - min(xs), max(ys) - min(ys), max(zs) - min(zs))


def main():
    built = {
        "leaf_pivot": leaf_pivot(),
        "gate_leaf": gate_leaf(),
        "barn_leaf": barn_leaf(),
        "portcullis": portcullis(),
        "gate_housing": gate_housing(),
        "arch_head": arch_head(),
        "arch_jambs": arch_jambs(),
    }
    failures = 0
    print(f"{'name':<14} {'bbox X x Y x Z':<24} {'tris':>5}  target")
    for name, geom in built.items():
        dims = tuple(round(d, 6) for d in bbox(geom))
        tris = len(geom["idx"]) // 3
        want = TARGETS[name]
        ok = all(abs(a - b) < 1e-9 for a, b in zip(dims, want))
        if not ok:
            failures += 1
        dims_s = " x ".join(f"{d:.3f}" for d in dims)
        print(f"{name:<14} {dims_s:<24} {tris:>5}  {'ok' if ok else f'FAIL want {want}'}")
    # hinge law: leaf geometry starts at the pivot, x=0, on the floor, y=0
    lp = built["leaf_pivot"]
    assert abs(min(p[0] for p in lp["pos"])) < 1e-9, "leaf must start at hinge x=0"
    assert abs(min(p[1] for p in lp["pos"])) < 1e-9, "leaf must start at floor y=0"
    print()
    if failures:
        print(f"FAIL {failures} envelope(s)")
        return 1
    print("PASS all envelopes exact, hinge pivots on the lattice")
    return 0


if __name__ == "__main__":
    sys.exit(main())
