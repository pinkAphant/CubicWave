"""Rooftop industrial copper_patina antenna mast seated at z=0."""
import sand3d as s3d

COPPER = ("copper", "#499B88")
BRONZE = ("copper", "#7A5430")
STEEL = ("steel", "#343A40")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast_base", 220, 120), *BRONZE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast_pole", 80, 2280), *COPPER), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("dish_drum_1", 420, 120), *BRONZE), x=160, z=1400))
        parts.append(s3d.at(s3d.material(s3d.cylinder("dish_drum_2", 340, 100), *COPPER), x=-140, z=1850))
        parts.append(s3d.at(s3d.material(s3d.sphere("top_beacon", 120), *COPPER), z=2280))
    return s3d.assembly("roof_cop_antenna_mast", *parts)
