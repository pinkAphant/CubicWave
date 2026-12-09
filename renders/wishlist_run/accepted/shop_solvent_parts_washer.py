"""shop_solvent_parts_washer — 780x560x1140 mm 20-gallon solvent parts-washer tub.

Painted-metal (#c82824) steel sink tub on four legs with lower shelf, hinged
fusible-link lid, and gooseneck steel (#cfd6dc) nozzle.
"""
import sand3d as s3d

RED = ("painted_metal", "#c82824")
STEEL = ("steel", "#cfd6dc")
DARK = ("painted_metal", "#2b2e33")

W, D, H = 780, 560, 1140


def build():
    parts = []
    # four legs z=0..620
    for i, (lx, ly) in enumerate(((-330, -220), (330, -220), (-330, 220), (330, 220))):
        parts.append(s3d.at(s3d.material(s3d.box("washer_leg_%d" % i, 40, 40, 620), *DARK), x=lx, y=ly, z=0))
    # lower shelf z=120..140
    parts.append(s3d.at(s3d.material(s3d.box("washer_lower_shelf", 700, 480, 20), *RED), z=120))
    # sink tub: outer shell with open cavity
    tub = s3d.at(s3d.material(s3d.box("washer_tub", 780, 560, 340), *RED), z=620)
    tub = s3d.cut(tub, s3d.at(s3d.box("washer_tub_cavity", 700, 480, 300), z=680))
    parts.append(tub)
    # hinged lid: leaf + fusible link tab, pivoting on the rear edge
    lid = s3d.at(s3d.material(s3d.box("washer_lid", 780, 560, 24), *RED), z=960)
    link = s3d.at(s3d.material(s3d.box("washer_fusible_link", 60, 60, 40), *STEEL), x=300, y=-200, z=984)
    lid_grp = s3d.group("washer_lid_group", lid, link)
    s3d.joint("lid_hinge", lid_grp, on=s3d.bbox(tub, "+Y+Z"), kind="revolute", axis="X", range=(0, 95))
    parts.append(lid_grp)
    # gooseneck nozzle on the rear rim
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("washer_nozzle_riser", 30, 120), *STEEL), x=-280, y=200, z=960))
        parts.append(s3d.at(s3d.material(s3d.torus("washer_nozzle_gooseneck", 120, 26), *STEEL), x=-280, y=200, z=1080, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("washer_nozzle_spout", 26, 90), *STEEL), x=-280, y=140, z=1080, rx=90))
    return s3d.assembly("shop_solvent_parts_washer", *parts)
