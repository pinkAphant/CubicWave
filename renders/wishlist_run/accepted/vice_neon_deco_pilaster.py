"""Vice City C12 sunset_neon deco pilaster seated at z=0."""
import sand3d as s3d

PURPLE = ("painted_metal", "#3C1E5C")
MAGENTA = ("light", "#FF2E93")
CYAN = ("light", "#00F0FF")
CONCRETE = ("concrete", "#D8D4C8")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("plinth", 550, 120), *PURPLE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("shaft", 420, 2080), *PURPLE), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("neon_ring_1", 450, 40), *MAGENTA), z=760))
        parts.append(s3d.at(s3d.material(s3d.cylinder("neon_ring_2", 450, 40), *CYAN), z=1420))
        parts.append(s3d.at(s3d.material(s3d.cylinder("capital", 520, 200), *PURPLE), z=2200))
    return s3d.assembly("vice_neon_deco_pilaster", *parts)
