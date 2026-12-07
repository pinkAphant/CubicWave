"""Classic dual-reel studio holotape playback console (720x520x1380mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#5A6258")
TRIM = ("painted_metal", "#C89B38")
STEEL = ("steel", "#262A2E")
CHROME = ("chrome", "#CFD6DC")
GLOW = ("light", "#4BFF78")
GLASS = ("glass", "#DCEEF2")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_base", 720, 520, 80), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_bay", 690, 490, 717), *BODY), z=80))
    parts.append(s3d.at(s3d.material(s3d.wedge("upper_console", 690, 490, 583, top=249), *BODY), z=797))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("spool_l", 210, 42), *CHROME), x=-140, y=-170, z=1048, rx=74))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spool_r", 210, 42), *CHROME), x=140, y=-170, z=1048, rx=74))
    parts.append(s3d.at(s3d.material(s3d.box("readout_bar", 460, 24, 90), *GLOW), y=-256, z=772))
    return s3d.assembly("holotape_deck_studio_reel", *parts)
