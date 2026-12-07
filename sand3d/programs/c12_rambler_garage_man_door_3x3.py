"""C12 3000x220x3000 mm attached garage-to-house fire-rated partition wall seated at z=0"""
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
    w, d, h = 3000, 220, 3000
    ow, oh = 900, 2100
    side = (w - ow) // 2
    parts = [box("left_pier", side, d, h, CERAMIC, x=-(ow+side)//2),
             box("right_pier", side, d, h, CERAMIC, x=(ow+side)//2),
             box("threshold", ow, 220, 150, CONCRETE, x=0, z=75)]
    jd = 180
    left_jamb = box("left_jamb", 40, jd, oh, ALUMINIUM, x=-(ow//2+20), y=0, z=oh//2, anchor="center")
    right_jamb = box("right_jamb", 40, jd, oh, ALUMINIUM, x=(ow//2+20), y=0, z=oh//2, anchor="center")
    parts += [left_jamb, right_jamb]
    # lintel stepped 4 mm above the jambs so faces stay distinct
    lintel_z = oh + 4
    lintel_h = h - lintel_z
    parts.append(box("lintel", ow, d, lintel_h, CERAMIC, x=0, z=lintel_z))
    dw, dh = 880, 2080
    door = box("door_panel", dw, 40, dh, PAINTED_METAL, x=-20, y=-30, z=20+dh//2, anchor="center")
    handle = box("lever", 150, 30, 40, CHROME, x=300, y=-65, z=1050, anchor="center")
    leaf = s3d.group("garage_man_door_leaf", door, handle)
    s3d.joint("garage_man_door_hinge", leaf, on=s3d.bbox(left_jamb, "+X-Z"),
              kind="revolute", axis="Z", range=(0, 100))
    parts.append(leaf)
    return s3d.assembly("c12_rambler_garage_man_door_3x3", *parts)


if __name__ == '__main__':
    s3d.export(build(), 'out_sand3d/c12_rambler_garage_man_door_3x3.glb')
