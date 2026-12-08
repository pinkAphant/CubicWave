"""Gnarled Oak Druid Staff with leaf collar and glowing forest amber orb."""
import sand3d as s3d

BARK = ("bark", "#5E4028")
LEAF = ("leaf", "#388E3C")
AMBER = ("light", "#68FF58")


def build():
    parts = []
    with s3d.facets(8):
        # Rooted base seated at z=0
        root_base = s3d.at(s3d.cone("staff_root_base", 160, 120, 96), z=0)
        parts.append(s3d.material(root_base, *BARK))

        # Twisted gnarled oak shaft (z=120..1420)
        shaft = s3d.at(s3d.cone("gnarled_oak_shaft", 56, 1300, 44), z=120)
        parts.append(s3d.material(shaft, *BARK))

        # Leaf sprout collar at z=1320
        for i in range(4):
            leaf = s3d.at(
                s3d.wedge(f"leaf_sprout_{i}", 48, 24, 120, top=8),
                x=0,
                y=34,
                z=1320,
                rz=i * 90,
            )
            parts.append(s3d.material(leaf, *LEAF))

        # Forked top cradling glowing forest amber orb (z=1420..1720)
        fork_l = s3d.at(s3d.wedge("fork_left", 28, 28, 180, top=16), x=-34, z=1400, ry=-14)
        fork_r = s3d.at(s3d.wedge("fork_right", 28, 28, 180, top=16), x=34, z=1400, ry=14)
        parts.extend([s3d.material(fork_l, *BARK), s3d.material(fork_r, *BARK)])

        orb = s3d.at(s3d.sphere("forest_amber_orb", 110), z=1610)
        parts.append(s3d.material(orb, *AMBER))

    return s3d.assembly("wizard_staff_gnarled_oak", *parts)
