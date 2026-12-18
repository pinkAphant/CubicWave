"""part_v8_chrome_air_cleaner — 380x380x140 mm round muscle-car air cleaner.

Chrome spun top and base plates (s3d.facets(14)) sandwiching a pleated fabric
filter ring with a central wingnut, seated at z=0.
"""
import sand3d as s3d

CHROME = ("chrome", "#cfd6dc")
FABRIC = ("fabric", "#e89a42")

D = 380


def build():
    with s3d.facets(14):
        base = s3d.at(s3d.material(s3d.cylinder("base_plate", D, 12), *CHROME), z=0)
        filter_ring = s3d.at(s3d.material(s3d.cylinder("filter_ring", 360, 96), *FABRIC), z=12)
        top = s3d.at(s3d.material(s3d.cylinder("top_plate", D, 12), *CHROME), z=108)
        dome = s3d.at(s3d.material(s3d.cylinder("top_dome", 220, 12), *CHROME), z=120)
        wingnut = s3d.at(s3d.material(s3d.cylinder("wingnut", 44, 8), *CHROME), z=132)

    return s3d.assembly("part_v8_chrome_air_cleaner", base, filter_ring, top, dome, wingnut)
