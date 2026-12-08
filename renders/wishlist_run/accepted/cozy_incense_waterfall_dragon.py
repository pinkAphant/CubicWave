"""Glazed ceramic dragon-cliff backflow incense waterfall burner."""
import sand3d as s3d

CERAMIC = ("ceramic", "#2A2E36")
DRAGON = ("ceramic", "#38A3A5")
SMOKE = ("smoke", "#DCE4EC")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cliff_base", 140, 24), *CERAMIC), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("cliff_tier_1", 118, 42, d2=86), *CERAMIC), z=24))
        parts.append(s3d.at(s3d.material(s3d.cone("cliff_tier_2", 82, 42, d2=52), *CERAMIC), z=66))
        parts.append(s3d.at(s3d.material(s3d.cone("cliff_peak", 52, 48, d2=18), *CERAMIC), z=108))
        parts.append(s3d.at(s3d.material(s3d.cone("incense_cone", 22, 34, d2=4), *CERAMIC), x=-22, z=154))
        parts.append(s3d.at(s3d.material(s3d.cylinder("smoke_pool", 108, 12), *SMOKE), z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("smoke_cascade", 34, 118), *SMOKE), x=-22, z=36))
        parts.append(s3d.at(s3d.material(s3d.torus("dragon_coil", 68, 18), *DRAGON), x=22, z=118))
        parts.append(s3d.at(s3d.material(s3d.sphere("dragon_head", 28), *DRAGON), x=22, z=167))
    return s3d.assembly("cozy_incense_waterfall_dragon", *parts)
