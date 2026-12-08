"""Neoprene lip-balm holder sleeve with chrome split keyring and twist cap."""
import sand3d as s3d

NEOPRENE = ("fabric", "#2E7A8C")
CHROME = ("chrome", "#CFD6DE")
CAP = ("plastic", "#F2EFE9")


def build():
    with s3d.facets(8):
        sleeve = s3d.at(s3d.material(s3d.cylinder("balm_sleeve", 28, 62), *NEOPRENE), z=0)
        cap = s3d.at(s3d.material(s3d.cylinder("twist_balm_cap", 24, 14), *CAP), z=62)
        ring = s3d.at(s3d.material(s3d.torus("split_keyring", 20, 3), *CHROME), z=72)
    return s3d.assembly("lip_balm_keychain_sleeve", sleeve, cap, ring)
