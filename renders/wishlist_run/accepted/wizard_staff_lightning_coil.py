"""Arcane Tesla Coil Staff 200x200x1760 mm seated at z=0: insulated oak shaft,
spiral copper induction coil collar, and a glowing plasma arc sphere."""
import sand3d as s3d

OAK = ("oak", "#5E3E26")
COPPER = ("copper", "#C8723A")
PLASMA = ("light", "#48D8FF")


def build():
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("staff_base", 200, 40), *OAK), z=0)
        shaft = s3d.at(s3d.material(s3d.cylinder("staff_shaft", 44, 1500), *OAK), z=40)
        collar = s3d.at(s3d.material(s3d.cylinder("coil_collar", 120, 120), *COPPER), z=1540)
        orb = s3d.at(s3d.material(s3d.sphere("plasma_orb", 200), *PLASMA), z=1560)
    return s3d.assembly("wizard_staff_lightning_coil", base, shaft, collar, orb)
