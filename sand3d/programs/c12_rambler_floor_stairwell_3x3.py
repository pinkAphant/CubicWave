"""C12 3000x3000x200 mm main-level floor deck with clear stairwell cutout seated at z=0"""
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
    deck = box("deck", 3000, 3000, 200, OAK, z=100)
    void = box("void_tool", 1150, 2650, 210, ("plastic", "#cccccc"), x=-925, y=0, z=100)
    s3d.cut(deck, void)
    # walnut bullnose trim around void edges, top flush with deck (z=200), bottom at 180
    trim = []
    # void edges: x=-925..175, y=-1325..1325
    trim.append(box("trim_left", 40, 2650, 20, WALNUT, x=-945, z=180))
    trim.append(box("trim_right", 40, 2650, 20, WALNUT, x=195, z=180))
    trim.append(box("trim_front", 1150, 40, 20, WALNUT, y=1345, z=180))
    trim.append(box("trim_back", 1150, 40, 20, WALNUT, y=-1345, z=180))
    return s3d.assembly("c12_rambler_floor_stairwell_3x3", deck, *trim)


if __name__ == '__main__':
    s3d.export(build(), 'out_sand3d/c12_rambler_floor_stairwell_3x3.glb')
