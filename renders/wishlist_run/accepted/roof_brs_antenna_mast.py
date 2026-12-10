"""Rooftop industrial brass_heritage antenna mast seated at z=0: aged brass (#b88f38) and cast iron (#2b2d30) rooftop microwave & cellular antenna mast with dish drums and guy-wire base. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

BRASS = ("brass", "#b88f38")
IRON = ("steel", "#2b2d30")
CERAMIC = ("ceramic", "#d8d2c4")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_plate", 800, 60), *IRON), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast_pole", 120, 2340), *BRASS), z=60))
        for dz in (1200, 1700, 2100):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"drum_{dz}", 420, 140), *IRON), z=dz))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cap_{dz}", 460, 30), *BRASS), z=dz + 140))
    return s3d.assembly("roof_brs_antenna_mast", *parts)
