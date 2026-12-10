"""Industrial gray and safety-yellow rooftop cupola with directional weathervane."""
import sand3d as s3d

GRAY = ("painted_metal", "#727880")
YELLOW = ("painted_metal", "#E5B822")
DARK = ("steel", "#2D323A")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cupola_base", 900, 120), *GRAY), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cupola_drum", 620, 680), *YELLOW), z=120))
        parts.append(s3d.at(s3d.material(s3d.cone("cupola_roof", 780, 420, d2=60), *GRAY), z=800))
        parts.append(s3d.at(s3d.material(s3d.cylinder("vane_mast", 44, 630), *DARK), z=1220))
        parts.append(s3d.at(s3d.material(s3d.box("vane_cross_ns", 320, 32, 32), *DARK), z=1520))
        parts.append(s3d.at(s3d.material(s3d.box("vane_cross_ew", 32, 320, 32), *DARK), z=1520))
        parts.append(s3d.at(s3d.material(s3d.box("vane_arrow", 420, 24, 120), *YELLOW), x=120, z=1730))
    return s3d.assembly("roof_haz_weathervane_cupola", *parts)
