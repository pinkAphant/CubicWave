"""Rooftop industrial galvanized antenna mast with dish drums and guy-wire base (800x800x2400 mm)."""
import sand3d as s3d

GALV = ("brushed_steel", "#9AA2A8")
IRON = ("steel", "#363A40")
WHITE = ("painted_metal", "#D8DCE0")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("base_plate", 800, 40), *IRON))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast_pole", 90, 2360), *GALV), z=40))
        for i, (dz, dd) in enumerate(((600, 420), (1150, 340), (1680, 260))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"drum_{i}", dd, 120), *WHITE), z=dz))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"boom_{i}", 36, dd), *IRON), x=-dd // 2, z=dz + 60, ry=90))
    return s3d.assembly("roof_galv_antenna_mast", *parts)
