"""Draynor Manor oversized mahogany wine tun with four iron hoops (760x760x1020mm)."""
import sand3d as s3d

WOOD_MAT = ('walnut', '#613624')
HOOP_MAT = ('steel', '#2E3136')
ACCENT_MAT = ('brass', '#DEC054')


def build():
    parts = []
    with s3d.facets(20):
        lower = s3d.cone("barrel_lower", 638, 510, 760)
        upper = s3d.at(s3d.cone("barrel_upper", 760, 510, 638), z=510)
        parts.extend([s3d.material(lower, *WOOD_MAT), s3d.material(upper, *WOOD_MAT)])
        for i, (hz, r_d) in enumerate(((90, 664), (346, 748), (673, 748), (930, 664))):
            hoop = s3d.at(s3d.torus("barrel_hoop_%d" % i, r_d, 26), z=hz)
            parts.append(s3d.material(hoop, *HOOP_MAT))
        chime = s3d.at(s3d.tube("top_chime", 638, 582, 44), z=1000)
        tap = s3d.at(s3d.cylinder("tap_body", 38, 120), y=-359, z=180, rx=90)
        lever = s3d.at(s3d.box("tap_lever", 20, 70, 56), y=-389, z=210)
        parts.extend([s3d.material(chime, *WOOD_MAT), s3d.material(tap, *ACCENT_MAT), s3d.material(lever, *ACCENT_MAT)])
    return s3d.assembly("barrel_wine_tun", *parts)
