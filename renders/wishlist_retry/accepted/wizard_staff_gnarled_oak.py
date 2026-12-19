"""Gnarled Oak Druid Staff with leaf collar and glowing forest amber orb."""
import sand3d as s3d

BARK = ("bark", "#5E4028")
LEAF = ("leaf", "#388E3C")
AMBER = ("light", "#68FF58")
BRASS = ("brass", "#C99F3C")


def build():
    parts = []
    with s3d.facets(8):
        # Twisted gnarled oak shaft (z=0..1480)
        parts.append(s3d.at(s3d.material(s3d.cylinder("staff_base_knot", 72, 120), *BARK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("staff_shaft_lower", 44, 720), *BARK), z=100, ry=2))
        parts.append(s3d.at(s3d.material(s3d.cylinder("staff_shaft_upper", 38, 680), *BARK), x=12, z=800, ry=-2))

        # Leaf sprout collar at z=1360
        parts.append(s3d.at(s3d.material(s3d.cylinder("leaf_collar_ring", 64, 36), *LEAF), x=12, z=1360))
        for i, (lx, ly, rz) in enumerate(((36, 0, 25), (-36, 0, -25), (0, 36, 0), (0, -36, 0))):
            parts.append(s3d.at(s3d.material(s3d.box(f"leaf_sprout_{i}", 16, 16, 64), *LEAF), x=12 + lx, y=ly, z=1380, rz=rz))

        # Forked top cradling glowing forest amber orb (top at z=1720)
        parts.append(s3d.at(s3d.material(s3d.box("fork_left", 18, 18, 140), *BARK), x=-24, z=1480, ry=12))
        parts.append(s3d.at(s3d.material(s3d.box("fork_right", 18, 18, 140), *BARK), x=48, z=1480, ry=-12))
        parts.append(s3d.at(s3d.material(s3d.sphere("forest_amber_orb", 110), *AMBER), x=12, z=1610))

    return s3d.assembly("wizard_staff_gnarled_oak", *parts)
