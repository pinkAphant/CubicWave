"""Bound Camp Torch Tripod 360x360x1240 mm: three crossed bark staves lashed with rope."""
import sand3d as s3d

BARK = ("bark", "#68482C")
ROPE = ("fabric", "#B89C70")
FLAME = ("light", "#FF7822")


def build():
    parts = []
    with s3d.facets(8):
        for i, (sx, sy) in enumerate(((1, 0), (-1, 0), (0, 1))):
            parts.append(s3d.material(s3d.at(s3d.cylinder(f"stave_{i}", 34, 1240), x=sx * 150, y=sy * 150, z=0), *BARK))
        parts.append(s3d.material(s3d.at(s3d.cylinder("rope_lash", 120, 40), z=900), *ROPE))
        parts.append(s3d.material(s3d.at(s3d.cone("torch_flame", 90, 220, d2=20), z=1020), *FLAME))
    return s3d.assembly("dungeon_light_camp_torch_bundle", *parts)
