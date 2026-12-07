"""C12 3000x140x3000 mm interior cased wide pass-through partition seated at z=0"""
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
    w, d, h = 3000, 140, 3000
    ow, oh = 1800, 2250
    pw = (w - ow) // 2
    parts = [box("left_pier", pw, d, oh, CERAMIC, x=-(ow+pw)//2),
             box("right_pier", pw, d, oh, CERAMIC, x=(ow+pw)//2),
             box("header", ow, d, h-oh, CERAMIC, x=0, z=oh)]
    # birch casing around opening (flush with the front face, still inside 140 mm depth)
    cas = 40
    parts += [box("casing_left", cas, cas, oh, BIRCH, x=-(ow//2+cas//2), y=-50),
              box("casing_right", cas, cas, oh, BIRCH, x=(ow//2+cas//2), y=-50),
              box("casing_head", ow, cas, cas, BIRCH, x=0, y=-50, z=oh),
              box("base_left", cas, cas, 120, BIRCH, x=-(ow//2+cas//2), y=-50, z=60),
              box("base_right", cas, cas, 120, BIRCH, x=(ow//2+cas//2), y=-50, z=60)]
    return s3d.assembly("c12_rambler_part_cased_arch_3x3", *parts)


if __name__ == '__main__':
    s3d.export(build(), 'out_sand3d/c12_rambler_part_cased_arch_3x3.glb')
