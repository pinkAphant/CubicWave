"""Double-sided diamond motel neon sign on fluted steel column (2000x520x4300mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#3B2854")
NEON_A = ("light", "#FF70A6")
NEON_B = ("light", "#70D6FF")
NEON_C = ("light", "#FFE156")
CONCRETE = ("concrete", "#A4ABB2")
CHROME = ("chrome", "#D2D8DE")
STEEL = ("steel", "#2E333B")


def build():
    parts = []
    # Fluted steel pedestal and rotated diamond cabinet
    parts.append(s3d.material(s3d.cylinder("base_flange_1", 640, 180), *CONCRETE))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_2", 210, 2600), *STEEL), z=180))
    parts.append(s3d.at(s3d.material(s3d.box("diamond_body_3", 1360, 320, 1360), *BODY), z=2780, ry=45))
    parts.append(s3d.at(s3d.material(s3d.box("diamond_neon_4", 1160, 344, 1160), *NEON_A), z=2880, ry=45))
    parts.append(s3d.at(s3d.material(s3d.box("diamond_core_5", 820, 360, 820), *BODY), z=3050, ry=45))
    parts.append(s3d.at(s3d.material(s3d.box("center_bar_6", 1480, 380, 220), *NEON_B), z=3340))
    parts.append(s3d.at(s3d.material(s3d.box("collar_vac_7", 860, 240, 280), *NEON_C), z=1920))
    return s3d.assembly("neon_motel_sign_diamond_double", *parts)
