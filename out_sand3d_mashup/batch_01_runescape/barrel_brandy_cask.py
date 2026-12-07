"""Ardougne aged brandy oak cask with brass bung and spigot (660x660x900mm)."""
import sand3d as s3d

WOOD_MAT = ('walnut', '#693E26')
HOOP_MAT = ('brass', '#D4AB46')
ACCENT_MAT = ('brass', '#E8C354')


def build():
    parts = []
    with s3d.facets(20):
        lower = s3d.cone("barrel_lower", 554, 450, 660)
        upper = s3d.at(s3d.cone("barrel_upper", 660, 450, 554), z=450)
        parts.extend([s3d.material(lower, *WOOD_MAT), s3d.material(upper, *WOOD_MAT)])
        for i, (hz, r_d) in enumerate(((90, 577), (306, 648), (594, 648), (810, 577))):
            hoop = s3d.at(s3d.torus("barrel_hoop_%d" % i, r_d, 26), z=hz)
            parts.append(s3d.material(hoop, *HOOP_MAT))
        chime = s3d.at(s3d.tube("top_chime", 554, 498, 44), z=880)
        tap = s3d.at(s3d.cylinder("tap_body", 38, 120), y=-317, z=180, rx=90)
        lever = s3d.at(s3d.box("tap_lever", 20, 70, 56), y=-347, z=210)
        parts.extend([s3d.material(chime, *WOOD_MAT), s3d.material(tap, *ACCENT_MAT), s3d.material(lever, *ACCENT_MAT)])
    return s3d.assembly("barrel_brandy_cask", *parts)
