"""Vice City C12 beach_pastel neon palm sign on pedestal base."""
import sand3d as s3d

BLUE = ("painted_metal", "#8EC5E6")
SAND = ("painted_metal", "#E0CBB0")
NEON = ("light", "#FF5DA2")
STEEL = ("brushed_steel", "#B8C2CC")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("pedestal_base", 400, 120), *BLUE))
        parts.append(s3d.at(s3d.material(s3d.cylinder("sign_post", 120, 1280), *BLUE), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("sun_disc", 620, 60), *SAND), y=30, z=1480, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("neon_sun_ring", 660, 20), *NEON), y=-30, z=1460, rx=90))
    return s3d.assembly("vice_beach_neon_palm_sign", *parts)
