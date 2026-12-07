"""C12 3000x420x3000 mm unfinished garage back storage wall seated at z=0"""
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
    parts = [box("concrete_curb", 3000, 420, 200, CONCRETE),
             box("stud_wall", 3000, 420, 2800, PINE, z=200),
             box("tool_panel", 3000, 40, 900, BIRCH, y=-190, z=1100)]
    # overhead shelf stays within the 420 mm wall depth
    shelf = box("storage_shelf", 3000, 400, 40, PINE, y=0, z=2200)
    parts.append(shelf)
    # steel brackets under shelf
    for x in (-1000, 0, 1000):
        brace = box(f"bracket_{x}", 40, 100, 120, STEEL, x=x, y=0, z=2160, rx=-45)
        parts.append(brace)
    return s3d.assembly("c12_rambler_garage_storage_wall_3x3", *parts)


if __name__ == '__main__':
    s3d.export(build(), 'out_sand3d/c12_rambler_garage_storage_wall_3x3.glb')
