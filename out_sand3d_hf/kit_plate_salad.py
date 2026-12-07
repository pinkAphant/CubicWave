"""kit_plate_salad — small footed 210 mm salad plate with shallow depression and sage lip."""
import sand3d as s3d

CERAMIC = ("ceramic", "#EFE6D5")
SAGE = ("ceramic", "#7D9B76")


def build():
    parts = []
    with s3d.facets(12):
        dish = s3d.at(s3d.cone("footed_salad_dish", 126, 22, d2=210), z=0)
        parts.append(s3d.material(dish, *CERAMIC))
    with s3d.facets(8):
        lip = s3d.at(s3d.tube("sage_outer_lip", 212, 196, 8), z=13)
        parts.append(s3d.material(lip, *SAGE))
    return s3d.assembly("kit_plate_salad", *parts)
