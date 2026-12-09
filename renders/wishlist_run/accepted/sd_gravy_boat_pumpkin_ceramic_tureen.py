"""sd_gravy_boat_pumpkin_ceramic_tureen — 260x260x210 mm pumpkin-shaped ceramic soup tureen.

Ribbed `ceramic` (#E66A1E) lidded bowl (s3d.facets(12)) with a curved `bark` (#5A3E28)
stem finial and a protruding `chrome` (#C8D0D6) ladle handle.
"""
import sand3d as s3d

CERAMIC = ("ceramic", "#E66A1E")
BARK = ("bark", "#5A3E28")
CHROME = ("chrome", "#C8D0D6")


def build():
    with s3d.facets(12):
        bowl = s3d.at(s3d.material(s3d.sphere("tureen_bowl", 200), *CERAMIC), z=0)
        lid = s3d.at(s3d.material(s3d.dome("tureen_lid", 210, 60), *CERAMIC), z=150)
        stem = s3d.at(s3d.material(s3d.cone("stem_finial", 34, 46, d2=20), *BARK), z=204)
        ladle = s3d.at(s3d.material(s3d.box("ladle_handle", 16, 16, 120), *CHROME),
                       x=122, z=90)
    parts = [bowl, lid, stem, ladle]
    for i, (x, y) in enumerate(((60, 0), (-60, 0), (0, 60), (0, -60))):
        rib = s3d.at(s3d.material(s3d.box(f"bowl_rib_{i}", 14, 14, 150), *CERAMIC),
                     x=x, y=y, z=0)
        parts.append(rib)
    return s3d.assembly("sd_gravy_boat_pumpkin_ceramic_tureen", *parts)
