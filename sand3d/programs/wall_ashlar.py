"""Castle ashlar: 375 mm courses, 750 mm blocks, half-block offset, 250 +/- 20 mm thick."""
import random

import sand3d as s3d

SEED = 11
COURSE, BLOCK, T, JITTER = 375, 750, 250, 20


def build(w=3000, h=3000):
    rnd = random.Random(SEED)
    wall = None
    row, z = 0, 0.0
    while z < h - 1e-9:
        zh = min(COURSE, h - z)
        phase = BLOCK / 2 if row % 2 else 0.0
        x = -w / 2
        first = True
        while x < w / 2 - 1e-9:
            bw = min(BLOCK if (first and not phase) else
                     (BLOCK - phase if first else BLOCK), w / 2 - x)
            t = T + rnd.randint(-JITTER, JITTER) // 5 * 5
            block = s3d.at(s3d.box("block", bw, t, zh), x=x + bw / 2, z=z)
            wall = block if wall is None else s3d.join(wall, block)
            x += bw
            first = False
        z += zh
        row += 1
    return wall


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_ashlar_3x3_var.glb")
