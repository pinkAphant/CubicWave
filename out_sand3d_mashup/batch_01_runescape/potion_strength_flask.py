"""Strength potion broad-shouldered flask with golden elixir (140x140x260mm)."""
import sand3d as s3d

GLASS_MAT = ('glass', '#F0F2E6')
LIQUID_MAT = ('water', '#E8B932')
CORK_MAT = ('oak', '#7D522E')
TRIM_MAT = ('copper', '#B0683C')


def build():
    parts = []
    with s3d.facets(20):
        body = s3d.cone("flask_body", 140, 150, 48)
        liq = s3d.at(s3d.cone("flask_liquid", 122, 105, 62), z=10)
        neck = s3d.at(s3d.cylinder("flask_neck", 48, 68), z=150)
        ring = s3d.at(s3d.torus("flask_ring", 54, 12), z=212)
        cork = s3d.at(s3d.cone("flask_cork", 36, 44, 44), z=216)
        parts.extend([s3d.material(body, *GLASS_MAT), s3d.material(liq, *LIQUID_MAT), s3d.material(neck, *GLASS_MAT), s3d.material(ring, *TRIM_MAT), s3d.material(cork, *CORK_MAT)])
    return s3d.assembly("potion_strength_flask", *parts)
