"""Three-tier snow-white snowman with carrot nose, red scarf, twig arms, and top hat (280x260x520 mm)."""
import sand3d as s3d

SNOW = ("snow", "#F4F8FB")
COAL = ("steel", "#1E2024")
CARROT = ("plastic", "#EE6A1E")
SCARF = ("fabric", "#C92424")
TWIG = ("bark", "#5A3A22")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.sphere("snow_base", 240), *SNOW))
        parts.append(s3d.at(s3d.material(s3d.sphere("snow_mid", 170), *SNOW), z=200))
        parts.append(s3d.at(s3d.material(s3d.sphere("snow_head", 118), *SNOW), z=340))
        parts.append(s3d.at(s3d.material(s3d.cone("carrot_nose", 18, 48, 0), *CARROT), y=-56, z=398, rx=90))
        for i, bz in enumerate((250, 290, 330)):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"coal_btn_{i}", 16), *COAL), y=-82, z=bz))
        parts.append(s3d.at(s3d.material(s3d.sphere("eye_l", 14), *COAL), x=-22, y=-54, z=414))
        parts.append(s3d.at(s3d.material(s3d.sphere("eye_r", 14), *COAL), x=22, y=-54, z=414))
        parts.append(s3d.at(s3d.material(s3d.torus("scarf_ring", 125, 24), *SCARF), z=336))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hat_brim", 136, 12), *COAL), z=446))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hat_crown", 88, 66), *COAL), z=458))
    parts.append(s3d.at(s3d.material(s3d.box("scarf_tail", 28, 14, 95), *SCARF), x=38, y=-68, z=255, ry=-12))
    parts.append(s3d.at(s3d.material(s3d.box("arm_l", 110, 14, 14), *TWIG), x=-125, z=310, ry=-24))
    parts.append(s3d.at(s3d.material(s3d.box("arm_r", 110, 14, 14), *TWIG), x=125, z=310, ry=24))
    return s3d.assembly("xmas_snowman_tophat_scarf", *parts)
