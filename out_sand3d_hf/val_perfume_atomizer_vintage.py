import sand3d as s3d

PINK = ("glass", "#f472b6")
BRASS = ("brass", "#d4a843")
RED = ("velvet", "#b82525")

WIDTH = 110
DEPTH = 95
HEIGHT = 165


def build():
    parts = []
    with s3d.facets(8):
        bottle = s3d.extrude("diamond_cut_flacon", s3d.polygon(8, 95), 80)
        parts.append(s3d.at(s3d.material(bottle, *PINK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("brass_sprayer_neck", 42, 22), *BRASS), z=80))
        parts.append(s3d.at(s3d.material(s3d.cylinder("atomizer_cap", 55, 15), *BRASS), z=102))
        parts.append(s3d.at(s3d.material(s3d.box("spray_nozzle", 24, 18, 16), *BRASS), x=18, z=106))
        parts.append(s3d.at(s3d.material(s3d.sphere("crimson_squeeze_bulb", 50), *RED), x=35, y=0, z=115))
        parts.append(s3d.material(s3d.wire("braided_bulb_hose", [(20, 0, 102), (35, 0, 125), (35, 0, 125)], 10), *RED))
        parts.append(s3d.at(s3d.material(s3d.cone("bulb_tassel", 22, 25, d2=12), *RED), x=35, z=90))
    return s3d.assembly("val_perfume_atomizer_vintage", *parts)
