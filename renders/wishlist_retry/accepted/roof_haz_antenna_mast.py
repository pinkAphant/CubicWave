"""Rooftop industrial hazard_hvac antenna mast seated at z=0: industrial gray (#727880) and safety yellow (#e5b822) rooftop microwave & cellular antenna mast with dish drums and guy-wire base. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

GRAY = ("painted_metal", "#727880")
YELLOW = ("painted_metal", "#e5b822")
DARK = ("steel", "#2A2E34")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast_base", 220, 120), *DARK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast_pole", 64, 2280), *GRAY), z=120))
        for dz in (1500, 1850, 2150):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"drum_{dz}", 260, 140), *YELLOW), z=dz))
    return s3d.assembly("roof_haz_antenna_mast", *parts)
