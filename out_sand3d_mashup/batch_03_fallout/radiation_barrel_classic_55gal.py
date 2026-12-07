"""Classic yellow-and-black 55-gallon nuclear waste drum (600x600x920mm)."""
import sand3d as s3d

DRUM = ("painted_metal", "#D8A824")
BAND = ("painted_metal", "#222528")
STEEL = ("steel", "#34383E")
WOOD = ("pine", "#8A6C48")
GLOW = ("light", "#6BFF38")


def build():
    parts = []
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_body", 580, 900), *DRUM), z=0))
        parts.append(s3d.at(s3d.material(s3d.torus("rib_22", 586, 28), *BAND), z=22))
        parts.append(s3d.at(s3d.material(s3d.torus("rib_300", 586, 28), *BAND), z=300))
        parts.append(s3d.at(s3d.material(s3d.torus("rib_600", 586, 28), *BAND), z=600))
        parts.append(s3d.at(s3d.material(s3d.torus("rib_878", 586, 28), *BAND), z=878))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bung_cap", 84, 34), *STEEL), x=140, z=886))
    return s3d.assembly("radiation_barrel_classic_55gal", *parts)
