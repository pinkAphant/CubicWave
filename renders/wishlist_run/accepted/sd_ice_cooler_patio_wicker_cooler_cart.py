"""Rolling patio wicker cooler cart with twin hinged lids."""
import sand3d as s3d

WICKER = ("oak", "#5E422C")
CHROME = ("chrome", "#CFD8E0")
RUBBER = ("rubber", "#22252A")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-360, 360):
            for sy in (-160, 160):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"caster_{sx}_{sy}", 70, 40), *RUBBER), x=sx, y=sy, z=0))

    # Hollowed wicker cabinet (880 x 480 x 680 at z=70)
    outer_box = s3d.at(s3d.material(s3d.box("wicker_cabinet", 880, 480, 680), *WICKER), z=70)
    inner_cut = s3d.at(s3d.box("cabinet_cavity", 820, 420, 620), z=110)
    parts.append(s3d.cut(outer_box, inner_cut))

    # Lower bottle shelf + chrome bottle opener
    parts.append(s3d.at(s3d.material(s3d.box("bottle_shelf", 820, 420, 20), *WICKER), z=320))
    parts.append(s3d.at(s3d.material(s3d.box("bottle_opener", 40, 40, 120), *CHROME), x=420, y=-100, z=620))

    # Twin hinged top lids (z=750..770)
    lid_l = s3d.at(s3d.material(s3d.box("lid_left", 430, 470, 20), *WICKER), x=-220, z=750)
    lid_r = s3d.at(s3d.material(s3d.box("lid_right", 430, 470, 20), *WICKER), x=220, z=750)
    parts.append(s3d.joint("lid_l_hinge", lid_l, on=s3d.bbox(outer_box, "-Y+Z"), kind="revolute", axis="X", range=(0, 95)))
    parts.append(s3d.joint("lid_r_hinge", lid_r, on=s3d.bbox(outer_box, "-Y+Z"), kind="revolute", axis="X", range=(0, 95)))

    return s3d.assembly("sd_ice_cooler_patio_wicker_cooler_cart", *parts)
