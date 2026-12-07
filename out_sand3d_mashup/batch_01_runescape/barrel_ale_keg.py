"""Lumbridge tavern oak ale keg with brass tap spigot (620x620x860mm)."""
import sand3d as s3d

WOOD_MAT = ('oak', '#7A5230')
HOOP_MAT = ('steel', '#34383F')
ACCENT_MAT = ('brass', '#D6AE48')


def build():
    parts = []
    with s3d.facets(20):
        lower = s3d.cone("barrel_lower", 520, 430, 620)
        upper = s3d.at(s3d.cone("barrel_upper", 620, 430, 520), z=430)
        parts.extend([s3d.material(lower, *WOOD_MAT), s3d.material(upper, *WOOD_MAT)])
        for i, (hz, r_d) in enumerate(((90, 542), (292, 608), (567, 608), (770, 542))):
            hoop = s3d.at(s3d.torus("barrel_hoop_%d" % i, r_d, 26), z=hz)
            parts.append(s3d.material(hoop, *HOOP_MAT))
        chime = s3d.at(s3d.tube("top_chime", 520, 464, 44), z=840)
        tap = s3d.at(s3d.cylinder("tap_body", 38, 120), y=-300, z=180, rx=90)
        lever = s3d.at(s3d.box("tap_lever", 20, 70, 56), y=-330, z=210)
        parts.extend([s3d.material(chime, *WOOD_MAT), s3d.material(tap, *ACCENT_MAT), s3d.material(lever, *ACCENT_MAT)])
    return s3d.assembly("barrel_ale_keg", *parts)
