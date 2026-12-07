"""C12 3000x3500x1500 mm pitched 6"""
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
    # profile in YZ: 500 mm flat eave + 6:12 slope over 3000 mm, total depth 3500 mm, height 1500 mm
    roof = profile("roof_deck", [(-500,0),(0,0),(3000,1460),(3000,1500),(0,40),(-500,40)], 3000,
                   ("painted_metal", "#373e45"))
    # fascia and gutter stay within the 3500 mm depth
    parts = [roof,
             box("fascia", 3000, 40, 150, BIRCH, y=-480),
             box("gutter", 3000, 80, 80, ALUMINIUM, y=-460)]
    return s3d.assembly("c12_rambler_roof_eave_overhang_3x3", *parts)


if __name__ == '__main__':
    s3d.export(build(), 'out_sand3d/c12_rambler_roof_eave_overhang_3x3.glb')
