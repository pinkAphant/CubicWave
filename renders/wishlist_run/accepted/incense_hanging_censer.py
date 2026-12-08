"""Standing hook-arm brass frame suspending a perforated spherical censer orb on chains."""
import sand3d as s3d

BRASS = ("brass", "#C29A3E")
ORB_BRASS = ("brass", "#B88E34")


def build():
    parts = []
    with s3d.facets(8):
        # Standing hook-arm frame seated at z=0
        base = s3d.at(s3d.cylinder("frame_base", 124, 14), z=0)
        parts.append(s3d.material(base, *BRASS))

        stem = s3d.at(s3d.cylinder("frame_stem", 16, 226), x=44, z=14)
        parts.append(s3d.material(stem, *BRASS))

        arm = s3d.at(s3d.box("frame_arm", 96, 16, 16), x=4, z=224)
        parts.append(s3d.material(arm, *BRASS))

        # Suspended spherical censer orb on chains
        for cx, cy in ((-24, -24), (-24, 24), (24, -24), (24, 24)):
            chain = s3d.at(s3d.cylinder(f"chain_{cx}_{cy}", 10, 100), x=cx, y=cy, z=124)
            parts.append(s3d.material(chain, *BRASS))

        orb = s3d.at(s3d.sphere("censer_orb", 104), z=20)
        parts.append(s3d.material(orb, *ORB_BRASS))

    return s3d.assembly("incense_hanging_censer", *parts)
