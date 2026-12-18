"""Triple-battery hex-prism painted_metal powerhouse box mod seated at z=0 with chrome top bezel and oversized glass cloud tank."""
import sand3d as s3d

SLATE = ("painted_metal", "#3C4854")
CHROME = ("chrome", "#BCC4CC")
GLASS = ("glass", "#D4EEF4")
GLOW = ("light", "#FF6B35")


def build():
    parts = []
    # Main hexagonal prism mod body (42 x 68 x 96 at z=0)
    parts.append(s3d.at(s3d.material(s3d.extrude("mod_body", s3d.polygon(6, 48), 96), *SLATE), z=0))
    # Chrome top bezel + 510 drip tip
    parts.append(s3d.at(s3d.material(s3d.box("chrome_bezel", 42, 68, 10), *CHROME), z=96))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("drip_tip", 14, 16), *CHROME), z=106))
        # Oversized glass cloud tank mounted on side (-X)
        parts.append(s3d.at(s3d.material(s3d.cylinder("cloud_tank", 36, 56), *GLASS), x=-28, z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_cap", 38, 10), *CHROME), x=-28, z=80))
        parts.append(s3d.at(s3d.material(s3d.cylinder("glow_coil", 18, 44), *GLOW), x=-28, z=26))
    asm = s3d.assembly("box_mod_triple_brick", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
