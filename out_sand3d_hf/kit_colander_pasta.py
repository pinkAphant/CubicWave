"""kit_colander_pasta — vintage teal enameled pasta colander with loop ears."""
import sand3d as s3d

TEAL = ("painted_metal", "#428B8A")


def build():
    parts = []
    with s3d.facets(8):
        foot = s3d.at(s3d.tube("pedestal_foot_ring", 120, 96, 14), z=0)
        parts.append(s3d.material(foot, *TEAL))
        bowl = s3d.at(s3d.cone("strainer_bowl", 116, 86, d2=230), z=14)
        cavity = s3d.at(s3d.cone("strainer_cavity_tool", 92, 74, d2=206),
                        z=26)
        bowl = s3d.cut(bowl, cavity)
        # recessed drain-dimple ring accent carved into the bowl wall
        groove = s3d.at(s3d.torus("drain_dimple_ring", 194, 8), z=52)
        bowl = s3d.cut(bowl, groove)
        parts.append(s3d.material(bowl, *TEAL))
        rim = s3d.at(s3d.torus("rolled_rim", 214, 12), z=96)
        parts.append(s3d.material(rim, *TEAL))
        # twin sturdy loop ear handles spanning 280 mm
        for sx in (-1, 1):
            inner = s3d.at(s3d.box(f"ear_inner_bar_{sx}", 12, 16, 38),
                           x=sx * 117, z=97)
            outer = s3d.at(s3d.box(f"ear_outer_bar_{sx}", 12, 16, 38),
                           x=sx * 133, z=97)
            top = s3d.at(s3d.box(f"ear_top_bar_{sx}", 20, 12, 12),
                         x=sx * 125, z=122)
            for p in (inner, outer, top):
                parts.append(s3d.material(p, *TEAL))
    return s3d.assembly("kit_colander_pasta", *parts)
