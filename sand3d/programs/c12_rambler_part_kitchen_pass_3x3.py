"""C12 3000x340x3000 mm contemporary kitchen-to-living breakfast pass-through partition seated at z=0"""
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
    w, d, h = 3000, 340, 3000
    ow, oh = 1700, 1100
    ob = 1020
    ot = ob + oh  # 2120
    pw = (w - ow) // 2
    parts = [box("left_pier", pw, d, h, CERAMIC, x=-(ow+pw)//2),
             box("right_pier", pw, d, h, CERAMIC, x=(ow+pw)//2),
             box("knee_wall", ow, d, ob-4, CERAMIC, x=0),
             box("upper_soffit", ow, d, h-ot, CERAMIC, x=0, z=ot)]
    # oak bar counter
    parts.append(box("bar_counter", 1692, 340, 40, OAK, x=0, z=1020))
    return s3d.assembly("c12_rambler_part_kitchen_pass_3x3", *parts)


if __name__ == '__main__':
    s3d.export(build(), 'out_sand3d/c12_rambler_part_kitchen_pass_3x3.glb')
