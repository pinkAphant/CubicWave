"""C12 3000x250x3000 mm poured `concrete` (#848582) basement egress wall seated at z=0 built from four separate solid members (left pier, right pier, lower sill wall z=0..1500, upper lintel z=2600..3000) leaving a genuine clear 1200x1100 mm open window aperture at z=1500..2600 mm (open aperture, no sash installed — receives egress window insert) with a sloped `concrete` (#9a9a95) sill ledge and top `pine` (#c89d66) sill plate."""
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
    ow, oh = 1200, 1100
    ob = 1500  # opening bottom
    ot = ob + oh  # 2600
    side = (w - ow) // 2
    parts = [box("left_pier", side, d, h, CONCRETE, x=-(ow+side)//2),
             box("right_pier", side, d, h, CONCRETE, x=(ow+side)//2),
             box("lower_sill", ow, d, ob, CONCRETE, x=0),
             box("upper_lintel", ow, d, h-ot, CONCRETE, x=0, z=ot)]
    # exterior pine sill ledge under opening (kept within wall depth)
    parts.append(box("sill_ledge", ow+40, 40, 20, PINE, x=0, y=-(d//2-20), z=ob+10))
    return s3d.assembly("c12_rambler_bsmt_wall_egress_3x3", *parts)


if __name__ == '__main__':
    s3d.export(build(), 'out_sand3d/c12_rambler_bsmt_wall_egress_3x3.glb')
