"""Napping ginger-tabby alley cat curled into a faceted loaf (340x320x175 mm).

Flattened 10-facet orange-ochre velvet loaf resting flush on z=0 with darker
walnut-orange tabby dorsal stripe ribs, a tucked head dome with folded triangular
ears, and a thick segmented tail wrapped around the front.
"""
import sand3d as s3d

GINGER = ("velvet", "#C97B2E")
TABBY = ("walnut", "#7A4A1F")


def build():
    with s3d.facets(10):
        body = s3d.loft("loaf_body",
                        s3d.at(s3d.ellipse(340, 337), z=0),
                        s3d.at(s3d.ellipse(320, 316), z=70),
                        s3d.at(s3d.ellipse(230, 221), z=150),
                        s3d.at(s3d.ellipse(120, 116), z=175))
        head = s3d.at(s3d.sphere("tucked_head", 110), x=95, y=105, z=65)
    body = s3d.material(body, *GINGER)
    head = s3d.material(head, *GINGER)

    stripes = []
    for i, (sx, sy) in enumerate(((-15, -70), (-15, 70))):
        stripe = s3d.box(f"tabby_stripe_{i}", 60, 40, 18)
        stripes.append(s3d.at(s3d.material(stripe, *TABBY), x=sx, y=sy, z=156))

    ear_l = s3d.at(s3d.material(s3d.wedge("ear", 36, 20, 32), *GINGER),
                   x=78, y=116, z=143, rz=20)
    ear_r = s3d.at(s3d.material(s3d.wedge("ear", 36, 20, 32), *GINGER),
                   x=112, y=100, z=141, rz=-30)

    segs = []
    for i, (tx, ty, ta, tl) in enumerate(((-150, 55, 140, 69), (-105, 108, 85, 74),
                                          (-32, 95, 85, 90), (57, 87, 110, 78))):
        with s3d.facets(6):
            seg = s3d.cylinder(f"tail_seg_{i}", 34, tl)
        segs.append(s3d.at(seg, x=tx, y=ty, z=17, rx=90, rz=ta))
    tail = s3d.material(s3d.join(*segs), *GINGER)
    with s3d.facets(6):
        tip = s3d.cylinder("tail_tip", 36, 20)
    tip = s3d.at(s3d.material(tip, *TABBY), x=130, y=60, z=17, rx=90, rz=110)

    return s3d.assembly("wild_alley_cat_curled",
                        body, head, *stripes, ear_l, ear_r, tail, tip)
