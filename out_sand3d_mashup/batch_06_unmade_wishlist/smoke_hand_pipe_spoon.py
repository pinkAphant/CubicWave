"""Blown-glass spoon hand pipe with bulbous bowl and tapered stem (118x48x44 mm)."""
import sand3d as s3d

GLASS = ("glass", "#2A8CE8")
STRIPE = ("glass", "#FF5983")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.sphere("spoon_bowl", 46), *GLASS), x=-34, z=0))
        parts.append(s3d.at(s3d.material(s3d.torus("bowl_rim", 22, 6), *STRIPE), x=-34, z=40))
        parts.append(s3d.at(s3d.material(s3d.cone("spoon_stem", 24, 72, 14), *GLASS), x=-16, z=22, ry=90))
        parts.append(s3d.at(s3d.material(s3d.sphere("carb_marble", 12), *STRIPE), x=-34, y=-22, z=18))
    return s3d.assembly("smoke_hand_pipe_spoon", *parts)
