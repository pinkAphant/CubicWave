"""Tiered dark-ceramic backflow waterfall incense burner with lotus basin and cone (115x115x145 mm)."""
import sand3d as s3d

CERAMIC = ("ceramic", "#2A2E36")
CONE = ("oak", "#8C5832")
SMOKE = ("smoke", "#DCE4EC")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("lotus_basin", 112, 24), *CERAMIC))
        parts.append(s3d.at(s3d.material(s3d.cone("rock_tier_1", 86, 48, 52), *CERAMIC), z=24))
        parts.append(s3d.at(s3d.material(s3d.cone("rock_tier_2", 56, 48, 28), *CERAMIC), z=72))
        parts.append(s3d.at(s3d.material(s3d.cone("incense_cone", 18, 24, 0), *CONE), z=120))
        parts.append(s3d.at(s3d.material(s3d.sphere("smoke_pool", 56), *SMOKE), z=12))
    return s3d.assembly("smoke_incense_burner_backflow", *parts)
