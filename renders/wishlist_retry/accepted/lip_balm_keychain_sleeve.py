"""Neoprene lip-balm holder sleeve with protruding twist cap and split keyring."""
import sand3d as s3d

NEOPRENE = ("fabric", "#2E7A8C")
CHROME = ("chrome", "#CFD6DE")
CAP = ("plastic", "#E8E4DA")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("sleeve_body", 28, 58), *NEOPRENE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("twist_cap", 24, 16), *CAP), z=58))
        parts.append(s3d.at(s3d.material(s3d.torus("split_keyring", 20, 10), *CHROME), z=74))
    return s3d.assembly("lip_balm_keychain_sleeve", *parts)
