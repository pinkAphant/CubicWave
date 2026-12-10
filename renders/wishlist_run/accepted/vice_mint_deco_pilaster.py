"""vice_mint_deco_pilaster: 550x550x2400 seafoam/coral Art Deco corner pilaster."""
import sand3d as s3d

MINT = ("painted_metal", "#7ED9C4")
CORAL = ("painted_metal", "#F26D5B")
CREAM = ("painted_metal", "#F5EFE0")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("plinth_1", 550, 120), *MINT))
        parts.append(s3d.at(s3d.material(s3d.cylinder("plinth_2", 470, 100), *CORAL), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("shaft_main", 380, 1960), *MINT), z=220))
        for i in range(8):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"flute_{i}", 44, 1960), *CREAM),
                                x=190, z=220, rz=i * 45))
        parts.append(s3d.at(s3d.material(s3d.cylinder("capital_1", 470, 100), *CORAL), z=2180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("capital_2", 550, 120), *MINT), z=2280))
    return s3d.assembly("vice_mint_deco_pilaster", *parts)
