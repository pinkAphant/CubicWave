"""Rooftop industrial concrete_tar antenna mast seated at z=0."""
import sand3d as s3d

TAR = ("concrete", "#525457")
GALV = ("brushed_steel", "#A8B0B6")
DARK = ("steel", "#2E3238")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast_base", 420, 140), *TAR), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast_pole", 120, 2260), *GALV), z=140))
        for i, dz in enumerate((900, 1500, 2100)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"dish_{i}", 340, 60), *DARK), z=dz))
    return s3d.assembly("roof_tar_antenna_mast", *parts)
