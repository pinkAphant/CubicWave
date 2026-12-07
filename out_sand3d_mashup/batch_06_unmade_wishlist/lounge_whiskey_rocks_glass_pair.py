"""Pair of heavy-bottomed old-fashioned rocks glasses with whiskey and ice spheres (200x95x95 mm)."""
import sand3d as s3d

GLASS = ("glass", "#E6F4FA")
WHISKEY = ("glass", "#C86414")
ICE = ("glass", "#F2FAFC")


def build():
    parts = []
    with s3d.facets(12):
        for i, gx in enumerate((-52, 52)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"rocks_glass_{i}", 84, 92), *GLASS), x=gx, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"whiskey_pour_{i}", 74, 42), *WHISKEY), x=gx, z=16))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"ice_sphere_{i}", 42), *ICE), x=gx, z=22))
    return s3d.assembly("lounge_whiskey_rocks_glass_pair", *parts)
