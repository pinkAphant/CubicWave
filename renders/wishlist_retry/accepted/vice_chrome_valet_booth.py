"""Vice City C12 penthouse_chrome valet booth with octagonal glass and chrome roof."""
import sand3d as s3d

BLACK = ("painted_metal", "#1A1C20")
CHROME = ("chrome", "#DCE2E8")
GLASS = ("glass", "#48C8E8")
LIGHT = ("light", "#FFE496")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("oct_plinth", 1200, 120), *BLACK))
        parts.append(s3d.at(s3d.material(s3d.cylinder("oct_counter", 1080, 880), *BLACK), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("oct_counter_trim", 1120, 40), *CHROME), z=980))
        parts.append(s3d.at(s3d.material(s3d.cylinder("oct_glass_band", 1040, 720), *GLASS), z=1020))
        parts.append(s3d.at(s3d.material(s3d.cylinder("oct_roof", 1200, 120), *CHROME), z=1740))
        parts.append(s3d.at(s3d.material(s3d.cylinder("oct_roof_crown", 1040, 40), *BLACK), z=1860))
        parts.append(s3d.at(s3d.material(s3d.cylinder("oct_beacon", 220, 120), *LIGHT), z=1900))
    return s3d.assembly("vice_chrome_valet_booth", *parts)
