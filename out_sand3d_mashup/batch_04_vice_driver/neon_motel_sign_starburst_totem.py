"""Flamingo-strip starburst neon motel totem on concrete plinth (1700x500x4500mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#243447")
NEON_A = ("light", "#FF5DA2")
NEON_B = ("light", "#FFCF56")
NEON_C = ("light", "#3CE8D4")
CONCRETE = ("concrete", "#C2B8A3")
CHROME = ("chrome", "#D2D8DE")
STEEL = ("steel", "#2E333B")


def build():
    parts = []
    # Octagonal concrete base and twin fluted columns
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("plinth_1", 780, 340), *CONCRETE))
    parts.append(s3d.at(s3d.material(s3d.cylinder("col_2", 90, 3600), *CHROME), x=-160, z=340))
    parts.append(s3d.at(s3d.material(s3d.cylinder("col_3", 90, 3600), *CHROME), x=160, z=340))
    # Main motel lozenge cabinet and top starburst crown
    parts.append(s3d.at(s3d.material(s3d.box("lozenge_4", 1360, 260, 1480), *BODY), z=2020))
    parts.append(s3d.at(s3d.material(s3d.box("glow_face_5", 1200, 280, 1180), *NEON_A), z=2170))
    parts.append(s3d.at(s3d.material(s3d.box("sub_bar_6", 920, 240, 280), *BODY), z=1520))
    parts.append(s3d.at(s3d.material(s3d.box("sub_glow_7", 800, 260, 140), *NEON_C), z=1590))
    parts.append(s3d.at(s3d.material(s3d.sphere("star_hub_8", 260), *NEON_B), z=3980))
    parts.append(s3d.at(s3d.material(s3d.box("star_ray_9", 1120, 70, 70), *NEON_B), z=4080))
    parts.append(s3d.at(s3d.material(s3d.box("star_ray_10", 1120, 70, 70), *NEON_B), z=4080, ry=45))
    parts.append(s3d.at(s3d.material(s3d.box("star_ray_11", 1120, 70, 70), *NEON_B), z=4080, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("star_ray_12", 1120, 70, 70), *NEON_B), z=4080, ry=135))
    return s3d.assembly("neon_motel_sign_starburst_totem", *parts)
