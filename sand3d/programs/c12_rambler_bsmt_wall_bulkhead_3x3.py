"""C12 3000x250x3000 mm poured `concrete` (#808280) cellar bulkhead wall seated at z=0 with separate left/right piers and lintel framing a clear 1100x1950 mm cellar entry opening, heavy `steel` (#4e545c) jamb frame, and a real inward-swinging flush `painted_metal` (#5b636b) steel security door with `brass` (#c9a24b) deadbolt plate hinged via `s3d.joint('cellar_inner_door_hinge', door_leaf, kind='revolute', axis='Z', range=(0, 100))`."""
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
    w, d, h = 3000, 250, 3000
    ow, oh = 1100, 1950
    side = (w - ow) // 2
    parts = [box("left_pier", side, d, h, CONCRETE, x=-(ow+side)//2),
             box("right_pier", side, d, h, CONCRETE, x=(ow+side)//2),
             box("lintel", ow, d, h-oh, CONCRETE, z=oh)]
    # steel jamb frame in opening cavity
    jd = 200
    left_jamb = box("left_jamb", 40, jd, oh, STEEL, x=-(ow//2+20), y=0)
    right_jamb = box("right_jamb", 40, jd, oh, STEEL, x=(ow//2+20), y=0)
    head_jamb = box("head_jamb", ow, jd, 40, STEEL, x=0, y=0, z=oh)
    parts += [left_jamb, right_jamb, head_jamb]
    # door leaf
    dw, dh = 1080, 1930
    door = box("door_panel", dw, 40, dh, ("painted_metal", "#5b636b"), x=-10, y=-30, z=10)
    plate = box("deadbolt_plate", 120, 10, 40, BRASS, x=400, y=-55, z=1050)
    leaf = s3d.group("cellar_door_leaf", door, plate)
    s3d.joint("cellar_inner_door_hinge", leaf, on=s3d.bbox(left_jamb, "+X-Z"),
              kind="revolute", axis="Z", range=(0, 100))
    parts.append(leaf)
    return s3d.assembly("c12_rambler_bsmt_wall_bulkhead_3x3", *parts)


if __name__ == '__main__':
    s3d.export(build(), 'out_sand3d/c12_rambler_bsmt_wall_bulkhead_3x3.glb')
