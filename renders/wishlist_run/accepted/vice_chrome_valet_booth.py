"""Vice City C12 penthouse_chrome valet booth seated at z=0: gloss black and mirror chrome octagonal valet kiosk with wrap-around glass and overhanging roof."""
import sand3d as s3d

BLACK = ("painted_metal", "#1A1C20")
CHROME = ("chrome", "#DCE2E8")
GLASS = ("glass", "#9FD8EC")
LIGHT = ("light", "#FFE45E")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("oct_plinth", 1200, 120), *BLACK))
        parts.append(s3d.at(s3d.material(s3d.cylinder("oct_base", 1100, 900), *BLACK), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("oct_glass_band", 1080, 700), *GLASS), z=1020))
        parts.append(s3d.at(s3d.material(s3d.cylinder("oct_crown", 1140, 80), *CHROME), z=1720))
        parts.append(s3d.at(s3d.material(s3d.cylinder("oct_roof", 1200, 120), *BLACK), z=1800))
        parts.append(s3d.at(s3d.material(s3d.cylinder("oct_finial", 160, 280), *CHROME), z=1920))
    for i in range(8):
        parts.append(s3d.at(s3d.material(s3d.box(f"mullion_{i}", 60, 60, 700), *CHROME),
                            x=520, z=1020, rz=i * 45))
    parts.append(s3d.at(s3d.material(s3d.box("beacon", 200, 200, 120), *LIGHT), z=2080))
    return s3d.assembly("vice_chrome_valet_booth", *parts)
