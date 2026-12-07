"""sleeping_bag_rolled — 480x240x240 mm rolled sleeping bag, axis along X, cinched by webbing straps."""
import sand3d as s3d

FABRIC = ("fabric", "#2F5B4A")
LINING = ("fabric", "#D97E36")
WEBBING = ("rubber", "#25282C")
BUCKLE = ("plastic", "#3E434A")


def build():
    with s3d.facets(8):
        roll = s3d.material(s3d.cylinder("rolled_bag", 240, 480), *FABRIC)
        roll = s3d.at(roll, ry=90, x=-240, z=120)
        parts = [roll]
        for sx in (-1, 1):
            end_cut = s3d.at(s3d.cylinder("spiral_recess_tool", 190, 40), ry=90 * sx, x=sx * 220, z=120)
            roll = s3d.cut(roll, end_cut)
            lining = s3d.at(s3d.material(s3d.cylinder("spiral_lining", 191, 12), *LINING),
                            ry=90 * sx, x=sx * 227, z=120)
            parts.append(lining)
        for sx in (-1, 1):
            strap = s3d.material(s3d.box("webbing_strap", 22, 236, 26), *WEBBING)
            strap = s3d.at(strap, x=sx * 130, z=214)
            parts.append(strap)
            buckle = s3d.at(s3d.material(s3d.box("strap_buckle", 46, 26, 34), *BUCKLE),
                            x=sx * 130, y=-106, z=100)
            parts.append(buckle)
    return s3d.assembly("sleeping_bag_rolled", *parts)
