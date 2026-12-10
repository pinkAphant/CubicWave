"""Vice City C12 sunset_neon neon palm sign seated at z=0: deep purple (#3c1e5c) with glowing magenta (#ff2e93) and cyan (#00f0ff) neon freestanding roadside neon palm-tree sign on pedestal base."""
import sand3d as s3d

PURPLE = ("painted_metal", "#3C1E5C")
MAGENTA = ("light", "#FF2E93")
CYAN = ("light", "#00F0FF")
STEEL = ("steel", "#2A2E34")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("pedestal_base", 400, 120), *STEEL))
        parts.append(s3d.at(s3d.material(s3d.cylinder("trunk_post", 110, 1280), *PURPLE), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("neon_trunk_glow", 130, 1240), *MAGENTA), z=140))
        parts.append(s3d.at(s3d.material(s3d.cylinder("crown_hub", 220, 140), *PURPLE), z=1380))
        for i in range(6):
            parts.append(s3d.at(s3d.material(s3d.box(f"frond_{i}", 360, 44, 44), *CYAN), x=0, z=1440, rz=i * 60))
    return s3d.assembly("vice_neon_neon_palm_sign", *parts)
