"""Rolling patio wicker cooler cart with twin hinged top lids."""
import sand3d as s3d

OAK = ("oak", "#5E422C")
CHROME = ("chrome", "#CFD8E0")
RUBBER = ("rubber", "#22252A")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-360, 360):
            for sy in (-160, 160):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"caster_{sx}_{sy}", 80, 40), *RUBBER), x=sx, y=sy, z=40))

    # Hollowed woven cabinet (z=80..780)
    outer = s3d.at(s3d.material(s3d.box("wicker_cabinet", 880, 480, 700), *OAK), z=80)
    inner = s3d.at(s3d.box("cooler_cavity", 820, 420, 640), z=140)
    parts.append(s3d.cut(outer, inner))

    # Lower bottle shelf
    parts.append(s3d.at(s3d.material(s3d.box("bottle_shelf", 820, 420, 20), *OAK), z=320))

    # Chrome bottle opener on front face
    parts.append(s3d.at(s3d.material(s3d.box("bottle_opener", 60, 24, 100), *CHROME), x=280, y=-252, z=520))

    # Twin hinged top lids (z=780..860)
    lid_l = s3d.at(s3d.material(s3d.box("lid_left", 430, 480, 80), *OAK), x=-220, z=780)
    lid_r = s3d.at(s3d.material(s3d.box("lid_right", 430, 480, 80), *OAK), x=220, z=780)
    s3d.joint("lid_l_hinge", lid_l, on=s3d.bbox(parts[1], "-X+Z"), axis="X", range=(0, 95))
    s3d.joint("lid_r_hinge", lid_r, on=s3d.bbox(parts[1], "+X+Z"), axis="X", range=(0, 95))

    return s3d.assembly("sd_ice_cooler_patio_wicker_cooler_cart", *parts, lid_l, lid_r)
