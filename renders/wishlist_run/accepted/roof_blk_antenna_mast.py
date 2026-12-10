"""Rooftop industrial matte_black antenna mast seated at z=0: matte black (#22252a) and brushed aluminum (#c4cbd1) rooftop microwave & cellular antenna mast with dish drums and guy-wire base. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

BLACK = ("painted_metal", "#22252A")
ALU = ("aluminium", "#C4CBD1")
STEEL = ("steel", "#3A4048")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast_base", 220, 120), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast_pole", 84, 2280), *BLACK), z=120))
        for dz in (1400, 1750, 2100):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"drum_{dz}", 260, 140), *ALU), z=dz))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"drum_cap_{dz}", 280, 24), *BLACK), z=dz + 140))
    return s3d.assembly("roof_blk_antenna_mast", *parts)
