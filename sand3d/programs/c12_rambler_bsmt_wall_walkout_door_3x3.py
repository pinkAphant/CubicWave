"""C12 3000x250x3000 mm rear walk-out basement exterior wall seated at z=0"""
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
    ow, oh = 950, 2100
    base_h = 1200
    side = (w - ow) // 2
    parts = [box("left_concrete_pier", side, d, base_h, CONCRETE, x=-(ow+side)//2),
             box("right_concrete_pier", side, d, base_h, CONCRETE, x=(ow+side)//2),
             box("left_siding_pier", side, 220, h-base_h-10, PINE, x=-(ow+side)//2, z=base_h+10),
             box("right_siding_pier", side, 220, h-base_h-10, PINE, x=(ow+side)//2, z=base_h+10),
             box("siding_lintel", ow, 220, h-oh-10, PINE, x=0, z=oh+10)]
    # aluminium threshold
    parts.append(box("threshold", ow, 60, 30, ALUMINIUM, x=0, y=-95))
    # jamb frame
    jd = 180
    left_jamb = box("left_jamb", 40, jd, oh, ALUMINIUM, x=-(ow//2+20), y=0)
    right_jamb = box("right_jamb", 40, jd, oh, ALUMINIUM, x=(ow//2+20), y=0)
    head_jamb = box("head_jamb", ow, jd, 40, ALUMINIUM, x=0, y=0, z=oh)
    parts += [left_jamb, right_jamb, head_jamb]
    # door leaf
    dw, dh = 940, 2080
    door = box("door_panel", dw, 40, dh, PAINTED_METAL, x=-25, y=-30, z=20)
    glass = box("door_lite", 500, 20, 500, GLASS, x=-25, y=-55, z=1400, opacity=0.48)
    handle = box("lever", 150, 30, 40, BRUSHED_STEEL, x=300, y=-65, z=1050)
    leaf = s3d.group("walkout_door_leaf", door, glass, handle)
    s3d.joint("bsmt_walkout_door_hinge", leaf, on=s3d.bbox(left_jamb, "+X-Z"),
              kind="revolute", axis="Z", range=(0, 105))
    parts.append(leaf)
    return s3d.assembly("c12_rambler_bsmt_wall_walkout_door_3x3", *parts)


if __name__ == '__main__':
    s3d.export(build(), 'out_sand3d/c12_rambler_bsmt_wall_walkout_door_3x3.glb')
