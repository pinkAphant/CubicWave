"""C12 3000x3000x200 mm interior ceiling cassette with attic access hatch seated at z=0"""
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
    slab = box("ceiling_slab", 3000, 3000, 176, CERAMIC)
    s3d.cut(slab, box("cutout_tool", 700, 1200, 210, ("plastic", "#cccccc"), z=100))
    # birch trim frame around hole on top, offset 4 mm above slab
    trim = []
    hw, hd = 700, 1200
    tw = 60
    trim.append(box("trim_left", tw, hd+2*tw, 20, BIRCH, x=-(hw//2+tw//2), z=180))
    trim.append(box("trim_right", tw, hd+2*tw, 20, BIRCH, x=(hw//2+tw//2), z=180))
    trim.append(box("trim_top", hw, tw, 20, BIRCH, y=(hd//2+tw//2), z=180))
    trim.append(box("trim_bottom", hw, tw, 20, BIRCH, y=-(hd//2+tw//2), z=180))
    # hatch panel (XY plane, thickness Z)
    hw2, hd2 = 680, 1180
    panel = box("hatch_panel", hw2, hd2, 40, BIRCH, x=0, y=0, z=20)
    pull = box("pull_ring", 80, 20, 20, BRASS, x=0, y=-25, z=30)
    leaf = s3d.group("attic_hatch_leaf", panel, pull)
    # hinge batten along -Y edge of opening
    hinge_batten = box("hinge_batten", hw, 40, 40, BIRCH, x=0, y=-(hd//2+20), z=20)
    s3d.joint("attic_hatch_hinge", leaf, on=s3d.bbox(hinge_batten, "+Y+Z"),
              kind="revolute", axis="X", range=(-95, 0))
    return s3d.assembly("c12_rambler_ceiling_attic_hatch_3x3", slab, hinge_batten, *trim, leaf)


if __name__ == '__main__':
    s3d.export(build(), 'out_sand3d/c12_rambler_ceiling_attic_hatch_3x3.glb')
