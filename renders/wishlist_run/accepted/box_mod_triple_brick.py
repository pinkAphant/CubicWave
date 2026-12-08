"""Triple-battery hex-prism painted_metal powerhouse box mod seated at z=0 with chrome top bezel and oversized glass cloud tank."""
import sand3d as s3d

METAL = ("painted_metal", "#3C4854")
CHROME = ("chrome", "#BCC4CC")
GLASS = ("glass", "#D4EEF4")
COIL = ("light", "#FF6B35")


def build():
    parts = []
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.cylinder("hex_body", 58, 104), *METAL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("chrome_bezel", 62, 12), *CHROME), z=104))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cloud_tank", 48, 22), *GLASS), z=116))
        parts.append(s3d.at(s3d.material(s3d.cylinder("coil_core", 14, 22), *COIL), z=116))
    return s3d.assembly("box_mod_triple_brick", *parts)
