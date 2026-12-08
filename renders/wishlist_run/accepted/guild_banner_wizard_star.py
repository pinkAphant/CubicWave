"""Wizard Star-Sigil Pennant 660x440x2280 mm seated at z=0: walnut pole, glowing star finial, indigo arcane banner."""
import sand3d as s3d

WALNUT = ("walnut", "#543420")
INDIGO = ("velvet", "#283478")
GOLD = ("light", "#ffe45e")


def build():
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("banner_base", 260, 60), *WALNUT), z=0)
        pole = s3d.at(s3d.material(s3d.cylinder("banner_pole", 48, 2120), *WALNUT), z=60)
        crossbar = s3d.at(s3d.material(s3d.cylinder("crossbar", 36, 660), *WALNUT), x=-330, y=-10, z=2120, ry=90)
        finial = s3d.at(s3d.material(s3d.sphere("star_finial", 110), *GOLD), z=2170)
    cloth = s3d.at(s3d.material(s3d.box("arcane_banner", 520, 24, 1240), *INDIGO), x=20, y=-14, z=880)
    sigil = s3d.at(s3d.material(s3d.box("star_sigil", 180, 12, 180), *GOLD), x=20, y=-30, z=1420)
    return s3d.assembly("guild_banner_wizard_star", base, pole, crossbar, finial, cloth, sigil)
