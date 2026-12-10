"""Rooftop industrial matte_black weathervane cupola seated at z=0."""
import sand3d as s3d

BLACK = ("painted_metal", "#22252A")
ALU = ("aluminium", "#C4CBD1")
COPPER = ("copper", "#B87333")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cupola_base", 900, 120), *BLACK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cupola_drum", 620, 680), *BLACK), z=120))
        parts.append(s3d.at(s3d.material(s3d.cone("cupola_roof", 760, 420, d2=60), *ALU), z=800))
        parts.append(s3d.at(s3d.material(s3d.sphere("cupola_finial", 120), *COPPER), z=1220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("vane_mast", 40, 510), *ALU), z=1340))
    parts.append(s3d.at(s3d.material(s3d.box("vane_cross_ns", 480, 24, 24), *ALU), z=1620))
    parts.append(s3d.at(s3d.material(s3d.box("vane_cross_ew", 24, 480, 24), *ALU), z=1620))
    parts.append(s3d.at(s3d.material(s3d.box("vane_arrow", 620, 18, 18), *ALU), z=1800))
    return s3d.assembly("roof_blk_weathervane_cupola", *parts)
