"""C12 3000x220x3000 mm attached garage exterior sidewall seated at z=0"""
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
    parts = [box("concrete_curb", 3000, 220, 500, CONCRETE),
             box("exterior_siding", 3000, 40, 2500, PINE, y=-90, z=500),
             box("sheathing", 3000, 140, 2500, PINE, z=500),
             box("interior_studs", 3000, 40, 2500, PINE, y=90, z=500)]
    # vertical studs at 600 mm centers
    for x in (-1200, -600, 0, 600, 1200):
        parts.append(box(f"stud_{x}", 40, 40, 2500, PINE, x=x, y=90, z=500))
    parts.append(box("fire_block", 2200, 40, 40, PINE, y=90, z=1730))
    return s3d.assembly("c12_rambler_garage_side_wall_3x3", *parts)


if __name__ == '__main__':
    s3d.export(build(), 'out_sand3d/c12_rambler_garage_side_wall_3x3.glb')
