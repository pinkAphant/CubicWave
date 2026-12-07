"""Rust wood-grade skirt: 3000 run x 900 tall, vertical planks + two battens.

The foundation wrap a base wears before it can afford stone. All one
material (pine), so one joined solid; depth 160 = planks 120 + battens 40.
"""
import sand3d as s3d

W, H = 3000, 900
WOOD = ("pine", "#a97b48")


def build(w=W, h=H):
    part = None
    n, pw = 10, w / 10
    for i in range(n):
        plank = s3d.material(s3d.at(s3d.box("plank", pw, 120, h),
                                    x=-w / 2 + pw * (i + 0.5)), *WOOD)
        part = plank if part is None else s3d.join(part, plank)
    for zc in (150, 750):
        batten = s3d.material(s3d.box("batten", w, 40, 60), *WOOD)
        part = s3d.join(part, s3d.at(batten, y=80, z=zc))
    return part


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/skirt_wood_3000x900.glb")
