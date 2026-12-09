"""Flared microwave horn antenna on steel pedestal seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#45494E")
HORN = ("painted_metal", "#7C8288")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("pedestal_base", 420, 60), *STEEL))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_column", 160, 1240), *STEEL), z=60))
        parts.append(s3d.at(s3d.material(s3d.cylinder("horn_neck", 240, 220), *HORN), z=1300))
        parts.append(s3d.at(s3d.material(s3d.cone("horn_flare", 240, 680, d2=1020), *HORN), z=1520))
        parts.append(s3d.at(s3d.material(s3d.cylinder("horn_mouth_rim", 1040, 40), *HORN), z=2160))
    return s3d.assembly("sat_dish_tropo_scatter_horn", *parts)
