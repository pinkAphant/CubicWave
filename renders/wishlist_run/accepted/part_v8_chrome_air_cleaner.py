"""part_v8_chrome_air_cleaner — 380x380x140 mm round muscle-car air cleaner.

Spun chrome top and base plates (s3d.facets(14)) sandwiching a pleated orange
fabric filter ring with a chrome center tube and a slotted wingnut on top.
"""
import sand3d as s3d

CHROME = ("chrome", "#cfd6dc")
FABRIC = ("fabric", "#e89a42")

D = 380


def build():
    with s3d.facets(14):
        base = s3d.at(s3d.material(s3d.cylinder("base_plate", D, 16), *CHROME), z=0)
        filter_ring = s3d.at(s3d.material(s3d.tube("filter_ring", 340, 280, 96), *FABRIC), z=16)
        tube = s3d.at(s3d.material(s3d.tube("center_tube", 120, 96, 124), *CHROME), z=16)
        top = s3d.at(s3d.material(s3d.cylinder("top_plate", D, 16), *CHROME), z=116)
        wingnut = s3d.at(s3d.material(s3d.cylinder("wingnut", 44, 24), *CHROME), z=116)
        wings = s3d.at(s3d.material(s3d.box("wingnut_wings", 120, 16, 16), *CHROME), z=124)

    return s3d.assembly("part_v8_chrome_air_cleaner", base, filter_ring, tube, top, wingnut, wings)
