"""Vice City C12 club_malibu hotel marquee seated at z=0: midnight navy (#1b2440) and hot pink (#ff4d8d) Art Deco hotel entrance marquee awning with stepped fins and neon trim. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

NAVY = ("painted_metal", "#1B2440")
PINK = ("painted_metal", "#FF4D8D")
NEON = ("light", "#FF4D8D")
STEEL = ("brushed_steel", "#B8C2CC")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_plinth", 950, 1200, 120), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_canopy", 950, 1200, 260), *NAVY), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("neon_trim", 970, 1220, 48), *NEON), z=340))
    parts.append(s3d.at(s3d.material(s3d.box("fin_l", 60, 1200, 420), *PINK), x=-445, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("fin_r", 60, 1200, 420), *PINK), x=445, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("crown_fin", 220, 1200, 220), *PINK), z=380))
    return s3d.assembly("vice_malibu_hotel_marquee", *parts)
