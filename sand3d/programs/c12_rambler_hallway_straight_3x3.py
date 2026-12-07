"""C12 3000x3000x3000 mm central rambler interior corridor cell seated at z=0"""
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
    parts = [box("floor", 3000, 3000, 40, OAK)]
    # two drywall walls flanking 1200 mm hallway
    wall_h = 2800
    parts.append(box("left_wall", 140, 3000, wall_h, CERAMIC, x=-670))
    parts.append(box("right_wall", 140, 3000, wall_h, CERAMIC, x=670))
    # ceiling soffit
    soffit = box("ceiling_soffit", 3000, 3000, 200, CERAMIC, z=2800)
    parts.append(soffit)
    # recessed downlight
    parts.append(cyl("downlight", 200, 40, ("light", "#fff2d4"), z=2760, facets=12))
    return s3d.assembly("c12_rambler_hallway_straight_3x3", *parts)


if __name__ == '__main__':
    s3d.export(build(), 'out_sand3d/c12_rambler_hallway_straight_3x3.glb')
