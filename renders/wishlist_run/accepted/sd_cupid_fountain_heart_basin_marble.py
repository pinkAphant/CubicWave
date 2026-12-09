"""sd_cupid_fountain_heart_basin_marble — 980x920x1180 mm marble heart-basin romantic fountain.

Seated at z=0: a `marble` (#EAE4DC) stepped heart pool (s3d.facets(12)) with a carved
water basin, a `water` (#72CAE8) surface, a central `brass` (#D4A23E) tiered lotus
nozzle, and `light` (#FF88B4) underwater uplights.
"""
import sand3d as s3d

W, D, H = 980, 920, 1180
MARBLE = ("marble", "#EAE4DC")
WATER = ("water", "#72CAE8")
BRASS = ("brass", "#D4A23E")
GLOW = ("light", "#FF88B4")

HEART = [(0, -460), (300, -260), (490, 20), (420, 260), (240, 340),
         (110, 250), (0, 140), (-110, 250), (-240, 340), (-420, 260),
         (-490, 20), (-300, -260)]


def build():
    parts = []
    with s3d.facets(12):
        # stepped heart pool: lower plinth + carved basin
        plinth = s3d.extrude("heart_pool_plinth", s3d.poly(HEART), 120)
        basin = s3d.extrude("heart_pool_basin", s3d.poly(HEART), 220)
        basin = s3d.at(basin, z=120)
        basin = s3d.shell(basin, 90, open="+Z")
        parts += [s3d.material(plinth, *MARBLE), s3d.material(basin, *MARBLE)]

        # water surface inside the basin
        water = s3d.extrude("heart_pool_water", s3d.poly(HEART), 140)
        water = s3d.at(water, z=130)
        parts.append(s3d.material(water, *WATER))

        # central brass lotus nozzle: stem + two flared tiers + bud
        with s3d.facets(8):
            stem = s3d.at(s3d.cylinder("lotus_stem", 90, 560), z=130)
            tier1 = s3d.at(s3d.cone("lotus_tier_low", 300, 120, d2=120), z=690)
            tier2 = s3d.at(s3d.cone("lotus_tier_high", 200, 110, d2=80), z=810)
            bud = s3d.at(s3d.sphere("lotus_bud", 110), z=920)
            parts += [s3d.material(stem, *BRASS), s3d.material(tier1, *BRASS),
                      s3d.material(tier2, *BRASS), s3d.material(bud, *BRASS)]

        # underwater uplights glowing through the water
        for i, (ux, uy) in enumerate([(-260, -120), (260, -120), (0, 200)]):
            with s3d.facets(6):
                lamp = s3d.at(s3d.cylinder(f"uplight_{i}", 70, 60), x=ux, y=uy, z=130)
            parts.append(s3d.material(lamp, *GLOW))
    return s3d.assembly("sd_cupid_fountain_heart_basin_marble", *parts)
