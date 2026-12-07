"""C12 3000x250x1200 mm vented crawlspace access stem wall seated at z=0"""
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
    w, d, h = 3000, 250, 1200
    ow, oh = 800, 650
    ob = 150
    ot = ob + oh
    side = (w - ow) // 2
    parts = []
    for sx, tag in ((-1,"left"),(1,"right")):
        # lower and upper pieces of each pier
        parts.append(box(f"{tag}_pier_lower", side, d, ob, CONCRETE, x=sx*(ow+side)//2))
        parts.append(box(f"{tag}_pier_upper", side, d, h-ot, CONCRETE, x=sx*(ow+side)//2, z=ot))
    parts.append(box("lintel", ow, d, h-ot, CONCRETE, x=0, z=ot))
    # steel jamb frame
    jd = 200
    left_jamb = box("left_jamb", 40, jd, oh, STEEL, x=-(ow//2+20), y=0, z=ob)
    right_jamb = box("right_jamb", 40, jd, oh, STEEL, x=(ow//2+20), y=0, z=ob)
    head_jamb = box("head_jamb", ow, jd, 40, STEEL, x=0, y=0, z=ot)
    parts += [left_jamb, right_jamb, head_jamb]
    # access door
    dw, dh = 760, 610
    door = box("door_panel", dw, 40, dh, PAINTED_METAL, x=-20, y=-30, z=ob+20)
    latch = box("turn_latch", 50, 20, 30, CHROME, x=280, y=-55, z=ob+480)
    leaf = s3d.group("crawlspace_hatch_leaf", door, latch)
    s3d.joint("crawlspace_hatch_hinge", leaf, on=s3d.bbox(left_jamb, "+X-Z"),
              kind="revolute", axis="Z", range=(0, 110))
    parts.append(leaf)
    return s3d.assembly("c12_rambler_crawlspace_access_3x1200", *parts)


if __name__ == '__main__':
    s3d.export(build(), 'out_sand3d/c12_rambler_crawlspace_access_3x1200.glb')
