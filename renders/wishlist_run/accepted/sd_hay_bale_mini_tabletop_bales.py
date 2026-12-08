"""Miniature decorative straw bale duo with jute twine and a mini gourd."""
import sand3d as s3d

PINE = ("pine", "#D6B05C")
JUTE = ("fabric", "#8C4A26")
GOURD = ("ceramic", "#E66C1E")


def build():
    parts = []
    with s3d.facets(8):
        for i, (bx, by, bz) in enumerate(((-75, 0, 0), (75, 0, 0))):
            parts.append(s3d.at(s3d.material(s3d.box(f"craft_hay_block_{i}", 160, 240, 110), *PINE), x=bx, y=by, z=bz))
            for j, tx in enumerate((-45, 45)):
                parts.append(s3d.at(s3d.material(s3d.box(f"jute_twine_{i}_{j}", 12, 244, 114), *JUTE), x=bx + tx, y=by, z=bz - 2))
        parts.append(s3d.at(s3d.material(s3d.sphere("mini_gourd", 72), *GOURD), x=0, y=0, z=110))
    return s3d.assembly("sd_hay_bale_mini_tabletop_bales", *parts)
