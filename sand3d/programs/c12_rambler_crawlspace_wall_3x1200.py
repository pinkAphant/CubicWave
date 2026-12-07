"""C12 3000x250x1200 mm rambler crawlspace perimeter stem wall seated at z=0"""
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
    # Stem wall stays within 250 mm thickness; a projecting 250x120 mm base lip
    # is the full-thickness lower course, while the upper wall steps in to 190 mm.
    parts = [box("footing", 3000, 250, 120, CONCRETE),
             box("wall", 3000, 190, 960, CONCRETE, z=120),
             box("mudsill", 3000, 250, 120, PINE, z=1080)]
    # vent opening cut and louver blades
    vent = box("vent_void", 420, 200, 220, ("plastic", "#cccccc"), x=0, y=0, z=760)
    s3d.cut(parts[1], vent)
    for i in range(6):
        z = 680 + i*28
        parts.append(box(f"louver_{i}", 380, 10, 6, ALUMINIUM, x=0, y=0, z=z, rx=-18))
    return s3d.assembly("c12_rambler_crawlspace_wall_3x1200", *parts)


if __name__ == '__main__':
    s3d.export(build(), 'out_sand3d/c12_rambler_crawlspace_wall_3x1200.glb')
