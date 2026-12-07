"""Rust stone-grade skirt: 3000 run x 900 tall, two staggered courses.

Blocks 1000 wide over joints at 500 — the wrap that stops the hatchet
brigade. One material, one solid; depth 300.
"""
import sand3d as s3d

W, H = 3000, 900
CH, D = 450, 300
STONE = ("concrete", "#7d7568")


def build(w=W, h=H):
    part = None
    # course 0: three blocks, joints at +/-500
    for x in (-1000, 0, 1000):
        b = s3d.material(s3d.box("block", 1000, D, CH), *STONE)
        part = b if part is None else s3d.join(part, s3d.at(b, x=x, z=0))
    # course 1: joints at 0 and +/-1000 -> 500, 1000, 1000, 500
    for x, w_ in ((-1250, 500), (-500, 1000), (500, 1000), (1250, 500)):
        b = s3d.material(s3d.box("block", w_, D, CH), *STONE)
        part = s3d.join(part, s3d.at(b, x=x, z=CH))
    return part


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/skirt_stone_3000x900.glb")
