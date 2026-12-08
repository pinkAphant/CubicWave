"""Gem Cutter Market Booth 1860x1180x2240 mm seated at z=0: walnut counter kiosk with velvet tray, faceted gems, and loupe lamp."""
import sand3d as s3d

WALNUT = ("walnut", "#583822")
VELVET = ("velvet", "#283878")
GEM_RUBY = ("light", "#FF3868")
GEM_SAPPHIRE = ("light", "#48E8FF")
GEM_EMERALD = ("light", "#58FF68")
BRASS = ("brass", "#D8A84E")
LAMP_LIGHT = ("light", "#FFE296")


def build():
    parts = []
    # Walnut counter kiosk (1860 x 1180 x 920)
    parts.append(s3d.at(s3d.material(s3d.box("counter_body", 1860, 1180, 880), *WALNUT), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("counter_top", 1860, 1180, 40), *WALNUT), z=880))

    # Velvet display tray + faceted gems
    parts.append(s3d.at(s3d.material(s3d.box("velvet_tray", 680, 420, 40), *VELVET), x=-320, z=920))
    with s3d.facets(8):
        for i, (gx, mat) in enumerate(((-520, GEM_RUBY), (-320, GEM_SAPPHIRE), (-120, GEM_EMERALD))):
            parts.append(s3d.at(s3d.material(s3d.cone(f"gem_{i}", 110, 140, d2=24), *mat), x=gx, z=960))

    # Loupe lamp post + glowing shade
    parts.append(s3d.at(s3d.material(s3d.box("lamp_post", 44, 44, 1280), *BRASS), x=640, y=320, z=920))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_arm", 420, 44, 44), *BRASS), x=440, y=320, z=2160))
    parts.append(s3d.at(s3d.material(s3d.cone("lamp_shade", 240, 140, d2=80), *LAMP_LIGHT), x=240, y=320, z=2060))

    return s3d.assembly("merchant_gem_cutter_booth", *parts)
