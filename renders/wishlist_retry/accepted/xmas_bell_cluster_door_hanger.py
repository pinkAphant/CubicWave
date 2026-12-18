"""Metric 180x95x340 mm trio of graduated brass cowbells on jute rope."""
import sand3d as s3d

OAK = ("oak", "#b5895a")
BRASS = ("brass", "#c99b45")


def build():
    with s3d.facets(8):
        # Jute rope seated at z=0 (180x95x340)
        rope = s3d.material(
            s3d.at(s3d.cylinder("jute_rope", 12, 340), y=20, z=0),
            *OAK,
        )
        parts = [rope]

        # 3 graduated brass cowbells with internal clappers
        bells = [
            (-55, 110, 62, 72),
            (0, 145, 72, 84),
            (55, 180, 62, 72),
        ]
        for i, (bx, bz, bd, bh) in enumerate(bells):
            bell = s3d.material(
                s3d.at(s3d.cone(f"cowbell_{i}", bd, bh, d2=bd * 0.65), x=bx, y=-18, z=bz),
                *BRASS,
            )
            clapper = s3d.material(
                s3d.at(s3d.sphere(f"clapper_{i}", 14), x=bx, y=-18, z=bz - 12),
                *BRASS,
            )
            parts.extend([bell, clapper])

    return s3d.assembly("xmas_bell_cluster_door_hanger", *parts)
