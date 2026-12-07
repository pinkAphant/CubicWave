"""Airtight glass stash jar with bamboo lid and silicone seal ring (86x86x112 mm)."""
import sand3d as s3d

GLASS = ("glass", "#E6F5FA")
BAMBOO = ("oak", "#C6935A")
SEAL = ("rubber", "#F2F2EE")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("jar_body", 84, 92), *GLASS))
        parts.append(s3d.at(s3d.material(s3d.torus("seal_ring", 78, 6), *SEAL), z=88))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bamboo_lid", 86, 18), *BAMBOO), z=92))
    return s3d.assembly("smoke_stash_jar_glass", *parts)
