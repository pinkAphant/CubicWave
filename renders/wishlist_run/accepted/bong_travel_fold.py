"""Collapsible accordion `rubber` (#2e688c) travel water pipe seated at z=0 with `steel` (#3c4248) snap lid and tuck-away `glass` (#d4eef4) stem."""
import sand3d as s3d

RUBBER = ("rubber", "#2E688C")
STEEL = ("steel", "#3C4248")
GLASS = ("glass", "#D4EEF4")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("travel_base", 112, 120), *RUBBER))
        parts.append(s3d.at(s3d.material(s3d.cylinder("accordion_bellows", 104, 80), *RUBBER), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("snap_lid", 112, 16), *STEEL), z=200))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tucked_stem", 22, 140), *GLASS), x=42, z=20))
    return s3d.assembly("bong_travel_fold", *parts)
