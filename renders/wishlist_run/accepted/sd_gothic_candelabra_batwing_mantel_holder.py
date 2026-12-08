"""Angular bat-wing mantel candle holder with brass saucer and glowing pillar candle."""
import sand3d as s3d

STEEL = ("steel", "#1C1F24")
BRASS = ("brass", "#B88A38")
CERAMIC = ("ceramic", "#E6DEC8")
FLAME = ("light", "#FF9E2C")


def build():
    parts = []
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("batwing_base", 140, 16), *STEEL), z=0)
        stem = s3d.at(s3d.material(s3d.cylinder("batwing_stem", 24, 160), *STEEL), z=16)
        saucer = s3d.at(s3d.material(s3d.cone("brass_saucer_cup", 48, 24, d2=110), *BRASS), z=176)
        candle = s3d.at(s3d.material(s3d.cylinder("pillar_candle", 48, 120), *CERAMIC), z=200)
        flame = s3d.at(s3d.material(s3d.cone("candle_flame", 16, 28, d2=0), *FLAME), z=320)
        parts.extend([base, stem, saucer, candle, flame])

    # Outstretched angular bat-wing silhouette frame (380 mm wide)
    wing_l = s3d.at(s3d.material(s3d.wedge("bat_wing_left", 190, 16, 110, top=0), *STEEL), x=-95, z=140)
    wing_r = s3d.at(s3d.material(s3d.wedge("bat_wing_right", 190, 16, 110, top=0), *STEEL), x=95, z=140)
    parts.extend([wing_l, wing_r])

    return s3d.assembly("sd_gothic_candelabra_batwing_mantel_holder", *parts)
