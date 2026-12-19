"""Vice City C12 penthouse_chrome carport canopy seated at z=0."""
import sand3d as s3d

BLACK = ("painted_metal", "#1A1C20")
CHROME = ("chrome", "#DCE2E8")
NEON = ("light", "#FF2D95")
STEEL = ("steel", "#23272E")


def build():
    parts = []
    # Gloss black base plinth & mirror chrome angled steel posts
    parts.append(s3d.at(s3d.material(s3d.box("canopy_plinth", 2200, 1800, 80), *BLACK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("post_l", 110, 110, 2120), *CHROME), x=-960, y=-760, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("post_r", 110, 110, 2120), *CHROME), x=960, y=-760, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("post_bl", 110, 110, 2120), *CHROME), x=-960, y=760, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("post_br", 110, 110, 2120), *CHROME), x=960, y=760, z=80))
    # Sweeping cantilevered roof shell + neon underglow strip
    parts.append(s3d.at(s3d.material(s3d.box("roof_shell", 2400, 2000, 140), *BLACK), z=2200))
    parts.append(s3d.at(s3d.material(s3d.box("roof_chrome_trim", 2440, 2040, 40), *CHROME), z=2180))
    parts.append(s3d.at(s3d.material(s3d.box("neon_underglow", 2100, 1600, 24), *NEON), z=2160))
    parts.append(s3d.at(s3d.material(s3d.box("crossbeam", 2040, 120, 120), *STEEL), z=2080))
    return s3d.assembly("vice_chrome_carport_canopy", *parts)
