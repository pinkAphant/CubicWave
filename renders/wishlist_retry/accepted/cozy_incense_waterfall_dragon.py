"""Glazed ceramic dragon-cliff backflow incense waterfall burner."""
import sand3d as s3d

DARK = ("ceramic", "#2a2e36")
JADE = ("ceramic", "#38a3a5")
SMOKE = ("smoke", "#dce4ec")
EMBER = ("light", "#ff7a36")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cliff_tier_1", 140, 24), *DARK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cliff_tier_2", 112, 24), *DARK), z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cliff_tier_3", 84, 24), *DARK), z=48))
        parts.append(s3d.at(s3d.material(s3d.cylinder("waterfall_pool", 108, 14), *SMOKE), z=72))
        parts.append(s3d.at(s3d.material(s3d.cone("dragon_head", 44, 56, d2=18), *JADE), x=-18, z=86))
        parts.append(s3d.at(s3d.material(s3d.cone("dragon_tail", 32, 68, d2=12), *JADE), x=22, z=86))
        parts.append(s3d.at(s3d.material(s3d.cone("incense_cone", 26, 42, d2=2), *DARK), x=0, z=116))
        parts.append(s3d.at(s3d.material(s3d.sphere("ember_tip", 10), *EMBER), x=0, z=156))
    return s3d.assembly("cozy_incense_waterfall_dragon", *parts)
