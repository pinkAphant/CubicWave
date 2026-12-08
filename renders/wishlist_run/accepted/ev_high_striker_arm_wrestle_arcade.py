"""Stylized low-poly high striker (arm wrestle arcade) seated at z=0."""
import sand3d as s3d

LEATHER = ("leather", "#8A2420")
STEEL = ("steel", "#3C4248")
DIAL = ("light", "#FFE45E")
CHROME = ("chrome", "#D8DEE6")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_base", 950, 850, 420), *LEATHER), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("arm_post", 180, 180, 730), *STEEL), x=280, z=420))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("strength_dial", 260, 60), *DIAL), x=280, y=-110, z=920, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("striker_pole", 48, 620), *CHROME), x=280, z=420))
        parts.append(s3d.at(s3d.material(s3d.sphere("striker_ball", 110), *STEEL), x=280, z=1040))
    return s3d.assembly("ev_high_striker_arm_wrestle_arcade", *parts)
