"""C12 3000x140x3000 mm residential interior partition wall with left-offset doorway seated at z=0"""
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
    ow, oh = 860, 2080
    cx = -750  # opening centre
    left_w = cx - (-w//2) - ow//2  # 320
    right_w = w//2 - (cx + ow//2)  # 1820
    parts = [box("left_pier", left_w, d, h, CERAMIC, x=(-w//2+left_w//2)),
             box("right_pier", right_w, d, h, CERAMIC, x=(w//2-right_w//2)),
             box("lintel", ow, d, h-oh, CERAMIC, x=cx, z=oh)]
    jd = 100
    left_jamb = box("left_jamb", 40, jd, oh, BIRCH, x=cx-ow//2-20, y=-20)
    right_jamb = box("right_jamb", 40, jd, oh, BIRCH, x=cx+ow//2+20, y=-20)
    head_jamb = box("head_jamb", ow, jd, 40, BIRCH, x=cx, y=-20, z=oh)
    parts += [left_jamb, right_jamb, head_jamb]
    dw, dh = 820, 2040
    door = box("door_leaf", dw, 40, dh, BIRCH, x=cx-20, y=-40, z=20)
    handle = box("lever", 150, 30, 35, BRASS, x=cx+300, y=-60, z=1050)
    leaf = s3d.group("int_left_door_leaf", door, handle)
    s3d.joint("int_door_left_hinge", leaf, on=s3d.bbox(left_jamb, "+X-Z"),
              kind="revolute", axis="Z", range=(0, 100))
    parts.append(leaf)
    return s3d.assembly("c12_rambler_part_door_left_3x3", *parts)


if __name__ == '__main__':
    s3d.export(build(), 'out_sand3d/c12_rambler_part_door_left_3x3.glb')
