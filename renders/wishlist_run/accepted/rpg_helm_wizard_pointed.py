"""Star-Patterned Wizard Hat 420x420x440 mm seated at z=0: wide-brimmed velvet fabric hat with bent conical spire, brass buckle band, and star accents."""
import sand3d as s3d

VELVET = ("velvet", "#28346E")
BRASS = ("brass", "#E8BE48")
STAR = ("brass", "#F2D264")


def _bent_cone(name, h, d_bot, d_top, bend_x):
    with s3d.facets(12):
        cone = s3d.cone(name, d_bot, h, d2=d_top)
    return s3d.at(cone, x=bend_x, z=0)


def build():
    with s3d.facets(12):
        brim = s3d.cylinder("hat_brim", 420, 24)
        brim = s3d.at(brim, z=0)
        brim = s3d.material(brim, *VELVET)

    with s3d.facets(12):
        band = s3d.cylinder("hat_band", 220, 44)
        band = s3d.at(band, z=24)
        band = s3d.material(band, *BRASS)

    with s3d.facets(12):
        crown = s3d.cone("hat_crown", 210, 220, d2=110)
        crown = s3d.at(crown, z=68)
        crown = s3d.material(crown, *VELVET)

    with s3d.facets(12):
        spire = s3d.cone("hat_spire", 160, 120, d2=16)
        spire = s3d.at(spire, x=100, z=280)
        spire = s3d.material(spire, *VELVET)

    stars = []
    for i, (sx, sy, sz) in enumerate([(-60, -95, 120), (60, -95, 120), (0, -105, 180)]):
        star = s3d.extrude(f"hat_star_{i}", s3d.polygon(5, 36), 12)
        star = s3d.at(star, x=sx, y=sy, z=sz, rx=90)
        stars.append(s3d.material(star, *STAR))

    return s3d.assembly("rpg_helm_wizard_pointed", brim, band, crown, spire, *stars)
