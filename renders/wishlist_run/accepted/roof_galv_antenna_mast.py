"""Rooftop industrial galvanized antenna mast seated at z=0: galvanized sheet steel (#9aa2a8) and dark iron (#363a40) rooftop microwave & cellular antenna mast with dish drums and guy-wire base. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

GALV = ("brushed_steel", "#9AA2A8")
IRON = ("steel", "#363A40")
DARK = ("painted_metal", "#23262A")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("base_plate", 800, 60), *IRON))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast_pole", 120, 2340), *GALV), z=60))
        for i, (dz, d) in enumerate(((600, 420), (1100, 520), (1600, 420))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"drum_{i}", d, 120), *DARK), z=dz))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"drum_cap_{i}", d * 0.6, 40), *GALV), z=dz + 120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_cap", 200, 60), *IRON), z=2340))
    return s3d.assembly("roof_galv_antenna_mast", *parts)
