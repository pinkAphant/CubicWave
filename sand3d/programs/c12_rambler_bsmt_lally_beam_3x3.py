"""C12 3000x3000x3000 mm basement structural girder bay seated at z=0"""
import sand3d as s3d
from c12_rambler_common import box, profile, framed_leaf

CONCRETE = ("concrete", "#8d8c87")
PINE = ("pine", "#c89d66")
BIRCH = ("birch", "#f7f5f0")
OAK = ("oak", "#be8f58")
WALNUT = ("walnut", "#6b482e")
STEEL = ("steel", "#7e848a")
PAINTED_METAL = ("painted_metal", "#384858")
GLASS = ("glass", "#9fd2ee")
ALUMINIUM = ("aluminium", "#b8bec4")
BRASS = ("brass", "#c9a24b")
CHROME = ("chrome", "#e6e8ea")
BRUSHED_STEEL = ("brushed_steel", "#aeb5bc")
CERAMIC = ("ceramic", "#f0ede5")
PLASTIC = ("plastic", "#e8eaec")
RUBBER = ("rubber", "#222428")


def cyl(name, d, h, material, x=0, y=0, z=0, facets=None, **kwargs):
    transforms = {k: kwargs.pop(k) for k in ("rx", "ry", "rz", "anchor") if k in kwargs}
    if facets:
        with s3d.facets(facets):
            ob = s3d.at(s3d.cylinder(name, d, h), x=x, y=y, z=z, **transforms)
    else:
        ob = s3d.at(s3d.cylinder(name, d, h), x=x, y=y, z=z, **transforms)
    return s3d.material(ob, *material, **kwargs)

def build():
    parts = [box("baseplate", 240, 240, 24, STEEL),
             cyl("lally_column", 110, 2736, PAINTED_METAL, z=24, facets=12)]
    # I-beam
    parts.append(box("bottom_flange", 3000, 220, 20, STEEL, z=2770, anchor="center"))
    parts.append(box("top_flange", 3000, 220, 20, STEEL, z=2990, anchor="center"))
    parts.append(box("web", 3000, 12, 200, STEEL, z=2880, anchor="center"))
    # corner bracing posts
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(box("corner_post", 100, 100, 2750, STEEL,
                             x=sx*1450, y=sy*1450))
    return s3d.assembly("c12_rambler_bsmt_lally_beam_3x3", *parts)


if __name__ == '__main__':
    s3d.export(build(), 'out_sand3d/c12_rambler_bsmt_lally_beam_3x3.glb')
