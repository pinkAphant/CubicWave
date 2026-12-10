"""Vice City C12 beach_pastel hotel marquee seated at z=0: powder blue (#8ecae6) and sandy beige (#e0cbb0) Art Deco hotel entrance marquee awning with stepped fins and neon trim. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

BLUE = ("painted_metal", "#8EC5E8")
BEIGE = ("painted_metal", "#E8D5B7")
NEON = ("light", "#FF5DA2")
STEEL = ("steel", "#23282D")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_plinth", 950, 1200, 120), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("post_l", 110, 110, 2080), *BEIGE), x=-360, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("post_r", 110, 110, 2080), *BEIGE), x=360, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_canopy", 950, 1200, 200), *BLUE), z=2200))
    parts.append(s3d.at(s3d.material(s3d.box("neon_trim", 970, 1220, 48), *NEON), z=2280))
    return s3d.assembly("vice_beach_hotel_marquee", *parts)
