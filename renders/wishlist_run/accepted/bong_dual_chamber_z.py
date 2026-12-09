"""Zig-zag Z-neck glass water pipe with offset upper chamber and ceramic bowl."""
import sand3d as s3d

GLASS = ("glass", "#d6eef4")
CERAMIC = ("ceramic", "#3888b8")


def build():
    parts = []
    with s3d.facets(12):
        # Wide beaker foot seated at z=0
        foot = s3d.at(s3d.cone("beaker_foot", 140, 120, d2=96), z=0)
        parts.append(s3d.material(foot, *GLASS))

        # Lower chamber (z=120..240)
        lower = s3d.at(s3d.cylinder("lower_chamber", 96, 120), z=120)
        parts.append(s3d.material(lower, *GLASS))

        # Offset upper chamber (z=240..360)
        upper = s3d.at(s3d.cylinder("upper_chamber", 96, 120), x=62, z=240)
        parts.append(s3d.material(upper, *GLASS))

        # Connecting neck bridge (z=220..260)
        bridge = s3d.at(s3d.cylinder("neck_bridge", 48, 60), x=48, z=220)
        parts.append(s3d.material(bridge, *GLASS))

        # Ceramic bowl on top of upper chamber (z=360..390)
        bowl = s3d.at(s3d.cone("ceramic_bowl", 36, 30, d2=56), x=62, z=360)
        parts.append(s3d.material(bowl, *CERAMIC))

    return s3d.assembly("bong_dual_chamber_z", *parts)
