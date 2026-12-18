"""680x420x1880 mm standing summer cookout surfboard welcome sign seated at z=0."""
import sand3d as s3d

SAND = ("sand", "#E2CFA2")
BLUE = ("glossy_plastic", "#2488C8")
YELLOW = ("glossy_plastic", "#F4E248")
LEI = ("leaf", "#FF5E9C")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.box("sand_base", 680, 420, 120), *SAND))
        parts.append(s3d.at(s3d.material(s3d.cylinder("surfboard_body", 340, 1760), *BLUE), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("surfboard_stripe", 356, 240), *YELLOW), z=1120))
        parts.append(s3d.at(s3d.material(s3d.sphere("lei_bead_1", 90), *LEI), x=-140, z=1380))
        parts.append(s3d.at(s3d.material(s3d.sphere("lei_bead_2", 90), *LEI), y=-140, z=1380))
        parts.append(s3d.at(s3d.material(s3d.sphere("lei_bead_3", 90), *LEI), x=140, z=1380))
        parts.append(s3d.at(s3d.material(s3d.sphere("lei_bead_4", 90), *LEI), y=140, z=1380))
    return s3d.assembly("sd_parade_podium_tiki_surfboard_welcome", *parts)
