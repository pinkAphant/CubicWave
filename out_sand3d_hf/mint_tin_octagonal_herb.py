"""Octagonal herbal lozenge tin with a stepped slip lid and brass crest."""
import sand3d as s3d

DIAMETER = 66
HEIGHT = 24
GREEN = ("painted_metal", "#3F6E48")
GOLD = ("brass", "#D6B04A")


def build():
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("octagonal_tin_base", 66, 10), *GREEN), z=0)
        lid = s3d.at(s3d.material(s3d.cylinder("octagonal_slip_lid", 66, 10), *GREEN), z=10)
        crest = s3d.at(s3d.material(s3d.cylinder("brass_crest_medallion", 34, 10), *GOLD), z=14)
    return s3d.assembly("mint_tin_octagonal_herb", base, lid, crest)
