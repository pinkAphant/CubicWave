"""kit_plate_dinner — chunky footed 270 mm dinner plate with recessed well and cobalt rim band."""
import sand3d as s3d

CERAMIC = ("ceramic", "#F4F1EA")
COBALT = ("ceramic", "#2E5A88")


def build():
    parts = []
    with s3d.facets(12):
        dish = s3d.at(s3d.cone("footed_dinner_dish", 165, 26, d2=270), z=0)
        parts.append(s3d.material(dish, *CERAMIC))
        well = s3d.at(s3d.cone("center_well_ring", 234, 8, d2=244), z=16)
        parts.append(s3d.material(well, *CERAMIC))
    with s3d.facets(8):
        band = s3d.at(s3d.tube("cobalt_rim_band", 272, 256, 8), z=17)
        parts.append(s3d.material(band, *COBALT))
    return s3d.assembly("kit_plate_dinner", *parts)
