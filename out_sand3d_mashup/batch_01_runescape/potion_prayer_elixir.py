"""Prayer potion tall fluted turquoise chalice bottle (126x126x295mm)."""
import sand3d as s3d

GLASS_MAT = ('glass', '#DCF5F0')
LIQUID_MAT = ('water', '#4CE0B3')
CORK_MAT = ('oak', '#8E6840')
TRIM_MAT = ('brushed_steel', '#A6B5C2')


def build():
    parts = []
    with s3d.facets(20):
        foot = s3d.cone("flute_foot", 96, 28, 52)
        body = s3d.at(s3d.cone("flute_body", 88, 165, 118), z=28)
        liq = s3d.at(s3d.cone("flute_liquid", 74, 125, 98), z=38)
        cap = s3d.at(s3d.dome("flute_shoulder", 118, 42), z=193)
        neck = s3d.at(s3d.cylinder("flute_neck", 44, 42), z=230)
        cork = s3d.at(s3d.cone("flute_cork", 34, 36, 42), z=260)
        parts.extend([s3d.material(foot, *TRIM_MAT), s3d.material(body, *GLASS_MAT), s3d.material(liq, *LIQUID_MAT), s3d.material(cap, *GLASS_MAT), s3d.material(neck, *GLASS_MAT), s3d.material(cork, *CORK_MAT)])
    return s3d.assembly("potion_prayer_elixir", *parts)
