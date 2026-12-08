"""Chrome sleigh bell with leather strap in an open velvet presentation box."""
import sand3d as s3d

VELVET = ("velvet", "#15803D")
CHROME = ("chrome", "#DCE2E8")
LEATHER = ("oak", "#7A4E2D")


def build():
    parts = [s3d.at(s3d.material(s3d.box("presentation_box_base", 85, 85, 18), *VELVET), z=0)]
    parts.append(s3d.at(s3d.material(s3d.box("presentation_box_back", 85, 10, 70), *VELVET), y=37, z=18))
    for x in (-37, 37):
        parts.append(s3d.at(s3d.material(s3d.box("presentation_box_side", 10, 65, 24), *VELVET), x=x, z=18))
    with s3d.facets(8):
        bell = s3d.at(s3d.material(s3d.sphere("silver_sleigh_bell", 58), *CHROME), y=-4, z=18)
        crown = s3d.at(s3d.material(s3d.torus("bell_crown_loop", 22, 10), *CHROME), y=-4, z=76, rx=90)
        parts.extend([bell, crown])
    strap = s3d.at(s3d.material(s3d.box("leather_bell_strap", 18, 12, 49), *LEATHER), y=-4, z=76)
    parts.append(strap)
    return s3d.assembly("xmas_polar_express_bell", *parts)
