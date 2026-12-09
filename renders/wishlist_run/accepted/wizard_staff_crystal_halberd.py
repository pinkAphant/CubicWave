"""Crystal Spell-Halberd Staff 260x120x1880 mm seated at z=0: fluted chrome pole, crescent glass mana axe-blade, glowing spear finial."""
import sand3d as s3d

CHROME = ("chrome", "#D0D8E0")
GLASS = ("glass", "#78E0FF")
LIGHT = ("light", "#38C8FF")


def build():
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("staff_foot", 120, 40), *CHROME), z=0)
        collar = s3d.at(s3d.material(s3d.cylinder("foot_collar", 80, 30), *CHROME), z=40)
        pole = s3d.at(s3d.material(s3d.cylinder("chrome_pole", 44, 1560), *CHROME), z=70)
        grip = s3d.at(s3d.material(s3d.cylinder("grip_band", 56, 180), *CHROME), z=820)
        socket = s3d.at(s3d.material(s3d.cylinder("blade_socket", 64, 90), *CHROME), z=1630)
        finial = s3d.at(s3d.material(s3d.cone("spear_finial", 56, 250, d2=0), *LIGHT), z=1630)

    # crescent mana axe-blade: glass blade plate + chrome back spine, rooted into socket
    blade = s3d.at(s3d.material(s3d.box("mana_blade", 22, 120, 220), *GLASS), x=100, z=1560)
    spine = s3d.at(s3d.material(s3d.box("blade_spine", 26, 40, 260), *CHROME), x=82, z=1540)

    return s3d.assembly("wizard_staff_crystal_halberd", base, collar, pole, grip, socket, finial, blade, spine)
