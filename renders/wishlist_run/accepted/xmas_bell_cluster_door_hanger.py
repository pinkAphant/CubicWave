"""Trio of graduated brass cowbells on jute rope."""
import sand3d as s3d

ROPE = ("oak", "#b5895a")
BRASS = ("brass", "#c99b45")


def build():
    parts = []
    with s3d.facets(8):
        for i, (bx, bz, bd, bh) in enumerate(((-52, 0, 62, 72), (0, 0, 76, 88), (52, 0, 62, 72))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cowbell_{i}", bd, bh), *BRASS), x=bx, z=bz))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"clapper_{i}", 18), *BRASS), x=bx, z=bz - 10))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"rope_{i}", 10, 340 - (bz + bh)), *ROPE), x=bx, z=bz + bh))
        parts.append(s3d.at(s3d.material(s3d.cylinder("rope_knot", 24, 24), *ROPE), z=316))
    return s3d.assembly("xmas_bell_cluster_door_hanger", *parts)
