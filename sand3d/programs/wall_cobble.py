"""Rough cobble masonry, 3000 module, stone thickness 100-300 mm (5 mm quantised).

Rows are partitioned independently so joints stagger; stones touch, no mortar part.
Deterministic: seed 67.
"""
import random

import sand3d as s3d

SEED = 67


def stones(w, h, rnd):
    """Yield (x_center, z_center, width, height, thickness) for every stone."""
    z = 0.0
    heights = [300, 340, 380, 420, 460]
    while z < h - 1e-9:
        sh = min(rnd.choice(heights), h - z)
        n = rnd.randint(4, 8)
        weights = [rnd.uniform(0.55, 1.45) for _ in range(n)]
        total = sum(weights)
        x = -w / 2
        for i, wt in enumerate(weights):
            nx = w / 2 if i == n - 1 else x + w * wt / total
            t = rnd.uniform(100, 300)
            t = min(300, max(100, round(t / 5) * 5))
            yield ((x + nx) / 2, z, nx - x, sh, t)  # z is the row BASE; at(z=) sets base
            x = nx
        z += sh


def build(w=3000, h=3000):
    """One named part, one recipe: the stone list IS the wall."""
    rnd = random.Random(SEED)
    wall = None
    last = len(list(stones(w, h, random.Random(SEED)))) - 1
    for i, (cx, zbase, sw, sh, t) in enumerate(stones(w, h, rnd)):
        if i == 0:
            t = 300  # the ladder's top, by construction: envelope thickness is exact
        if i == last:
            t = 100  # and its floor
        stone = s3d.at(s3d.box("stone", sw, t, sh), x=cx, z=zbase)
        wall = stone if wall is None else s3d.join(wall, stone)
    return wall


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_cobble_3x3_var.glb")
