"""Exact equilateral C12 triangle cobble plaza infill tile."""
import sand3d as s3d

SQRT3 = 3 ** 0.5
H = 1500 * SQRT3
SLAB = ("concrete", "#696864")
WARM = ("rock", "#837f77")
DARK = ("rock", "#605e59")
PIECE_META = {"colliderMode": "trimesh"}


def tri(inset):
    s = (H / 3 - inset) / (H / 3)
    return [(x * s, (y + H / 6) * s - H / 6)
            for x, y in ((-1500, -H / 2), (1500, -H / 2), (0, H / 2))]


def band(name, outer, inner, side, material):
    pts = [outer[side], outer[(side + 1) % 3], inner[(side + 1) % 3], inner[side]]
    ob = s3d.at(s3d.extrude(name, s3d.poly(pts), 20), z=130)
    return s3d.material(ob, *material)


def build():
    base = s3d.at(s3d.extrude("tri_plaza_slab", s3d.poly(tri(0)), 130), z=0)
    parts = [s3d.material(base, *SLAB)]
    for ring, (d0, d1, mat) in enumerate(((180, 480, WARM), (560, 800, DARK))):
        outer, inner = tri(d0), tri(d1)
        for side in range(3):
            parts.append(band(f"course_{ring}_{side}", outer, inner, side, mat))
    center = s3d.at(s3d.extrude("center_tri", s3d.poly(tri(820)), 20), z=130)
    parts.append(s3d.material(center, *WARM))
    return s3d.assembly("c12_cobble_plaza_tri_3m", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_cobble_plaza_tri_3m.glb")
