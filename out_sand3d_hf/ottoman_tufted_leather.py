"""Square tufted leather cocktail ottoman with lower shelf (840x840x430 mm)."""
import sand3d as s3d

OAK = ("oak", "#6E492B")
LEATHER = ("leather", "#7D4626")


def build():
    parts = []
    # Four turned oak legs
    with s3d.facets(6):
        for i, (lx, ly) in enumerate(((-360, -360), (360, -360), (-360, 360), (360, 360))):
            prof = s3d.poly([(20, 0), (28, 40), (24, 100), (28, 140), (20, 140)])
            leg = s3d.material(s3d.revolve("turned_leg_%d" % i, prof), *OAK)
            leg = s3d.at(leg, x=lx, y=ly, z=0)
            parts.append(leg)
    # Recessed oak lower display shelf
    shelf = s3d.material(s3d.box("lower_shelf", 740, 740, 25), *OAK)
    shelf = s3d.at(shelf, z=120)
    shelf = s3d.chamfer(shelf, 10)
    parts.append(shelf)
    # Apron block connecting shelf to the cushion
    apron = s3d.material(s3d.box("cushion_apron", 700, 700, 130), *OAK)
    apron = s3d.at(apron, z=145)
    parts.append(apron)
    # Thick chamfered leather cushion block at z=270..430
    cushion = s3d.material(s3d.box("leather_cushion", 840, 840, 160), *LEATHER)
    cushion = s3d.at(cushion, z=270)
    cushion = s3d.chamfer(cushion, 30)
    # 9 button-tuft dimples carved into the top face
    for r in (-250, 0, 250):
        for c in (-250, 0, 250):
            with s3d.facets(6):
                dimple = s3d.cylinder("tuft_dimple", 70, 12)
            dimple = s3d.at(dimple, x=r, y=c, z=418)
            cushion = s3d.cut(cushion, dimple)
    parts.append(cushion)
    # Tuft buttons sitting in the dimples
    with s3d.facets(6):
        for idx, (r, c) in enumerate([(a, b) for a in (-250, 0, 250) for b in (-250, 0, 250)]):
            btn = s3d.material(s3d.cylinder("tuft_button_%d" % idx, 40, 24), *LEATHER)
            btn = s3d.at(btn, x=r, y=c, z=408)
            parts.append(btn)
    return s3d.assembly("ottoman_tufted_leather", *parts)
