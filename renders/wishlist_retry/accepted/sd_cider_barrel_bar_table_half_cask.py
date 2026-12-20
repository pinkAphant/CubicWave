"""780x780x1020 mm oak barrel harvest pub table seated at z=0.

Banded oak barrel base (facets(12)) topped by a 780 mm circular walnut plank
tabletop with two ceramic cider mugs.
"""
import sand3d as s3d

OAK = ("oak", "#6E4628")
IRON = ("steel", "#3A3E44")
WALNUT = ("walnut", "#4E301C")
CERAMIC = ("ceramic", "#E6DEC8")


def build():
    parts = []
    with s3d.facets(12):
        barrel = s3d.at(s3d.material(s3d.cylinder("barrel_body", 640, 840), *OAK), z=0)
        band_lo = s3d.at(s3d.material(s3d.cylinder("barrel_band_lo", 664, 40), *IRON), z=120)
        band_hi = s3d.at(s3d.material(s3d.cylinder("barrel_band_hi", 664, 40), *IRON), z=680)
        parts += [barrel, band_lo, band_hi]
    top = s3d.at(s3d.material(s3d.cylinder("plank_tabletop", 780, 44), *WALNUT), z=840)
    parts.append(top)
    with s3d.facets(8):
        for i, (mx, my) in enumerate(((-140, 60), (150, -80))):
            mug = s3d.at(s3d.material(s3d.cylinder("cider_mug_%d" % i, 90, 130), *CERAMIC),
                         x=mx, y=my, z=884)
            parts.append(mug)
    return s3d.assembly("sd_cider_barrel_bar_table_half_cask", *parts)
