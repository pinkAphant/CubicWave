"""Flared microwave horn antenna on steel pedestal aimed at 20 deg elevation."""
import math
import sand3d as s3d

STEEL = ("steel", "#45494E")
HORN = ("painted_metal", "#7C8288")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.at(s3d.cylinder("pedestal_base", 420, 60), z=0), *STEEL))
        parts.append(s3d.material(s3d.at(s3d.cylinder("pedestal_column", 180, 1200), z=60), *STEEL))
        parts.append(s3d.material(s3d.at(s3d.cylinder("pedestal_collar", 260, 120), z=1260), *STEEL))
        parts.append(s3d.material(s3d.at(s3d.cylinder("waveguide_neck", 240, 260), z=1380), *HORN))
        parts.append(s3d.material(s3d.at(s3d.cone("waveguide_horn", 240, 760, d2=1040), z=1640), *HORN))
        parts.append(s3d.material(s3d.at(s3d.cylinder("horn_throat_ring", 280, 40), z=1620), *STEEL))
    parts.append(s3d.material(s3d.at(s3d.box("horn_support_arm", 220, 220, 120), z=1320), *STEEL))
    return s3d.assembly("sat_dish_tropo_scatter_horn", *parts)
