"""Miniature decorative straw bale duo with jute twine and a gourd."""
import sand3d as s3d

PINE = ("pine", "#D6B05C")
JUTE = ("fabric", "#8C4A26")
GOURD = ("ceramic", "#E66C1E")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("mini_hay_bale_lower", 240, 100), *PINE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mini_hay_bale_upper", 240, 100), *PINE), z=100))
        for i, z in enumerate((25, 75, 125, 175)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"jute_twine_{i}", 248, 10), *JUTE), z=z))
        parts.append(s3d.at(s3d.material(s3d.sphere("mini_gourd", 70), *GOURD), x=100, z=150))
    return s3d.assembly("sd_hay_bale_mini_tabletop_bales", *parts)
