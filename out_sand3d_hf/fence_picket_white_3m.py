"""Classic front-yard white pointed picket fence segment on C12 3000mm span at
z=0 (3000x120x1120mm). Chamfered birch posts with pyramid cap finials, two birch
rails, and 18 pointed-tip pickets.
"""
import sand3d as s3d

WHITE = ("birch", "#F3F0E8")
CAP = ("painted_metal", "#E8E4DA")


def build():
    parts = []
    for sx in (-1, 1):
        tag = "w" if sx < 0 else "e"
        post = s3d.chamfer(s3d.box(f"post_{tag}", 110, 120, 1050), 8)
        parts.append(s3d.material(s3d.at(post, x=sx * 1445, z=0), *WHITE))
        with s3d.facets(4):
            parts.append(s3d.material(
                s3d.at(s3d.cone(f"post_cap_{tag}", 110, 70), x=sx * 1445, z=1050),
                *CAP))
    for zr, tag in ((260, "bot"), (840, "top")):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"rail_{tag}", 2780, 40, 60), x=0, z=zr), *WHITE))
    for k in range(18):
        xc = -1360 + k * 160
        parts.append(s3d.material(
            s3d.at(s3d.box(f"picket_{k}", 80, 22, 900), x=xc, y=-31, z=100),
            *WHITE))
        parts.append(s3d.material(
            s3d.at(s3d.wedge(f"picket_tip_{k}", 80, 22, 80), x=xc, y=-31, z=1000),
            *WHITE))
    return s3d.assembly("fence_picket_white_3m", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/fence_picket_white_3m.glb")
