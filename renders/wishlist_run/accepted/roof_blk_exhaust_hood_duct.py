"""Rooftop industrial matte_black exhaust hood duct seated at z=0: matte black (#22252a) and brushed aluminum (#c4cbd1) commercial kitchen rooftop exhaust fan mushroom hood with elbow duct. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

BLACK = ("painted_metal", "#22252A")
ALU = ("aluminium", "#C4CBD1")


def build():
    s3d.facets(8)
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("duct_pipe", 320, 1080), *BLACK), x=-220, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hood_cap", 620, 120), *BLACK), x=-220, z=1080))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hood_collar", 360, 160), *ALU), x=-220, z=1200))
        parts.append(s3d.at(s3d.material(s3d.cylinder("elbow_pipe", 320, 620), *BLACK), x=-220, z=1080, ry=90))
    return s3d.assembly("roof_blk_exhaust_hood_duct", *parts)
