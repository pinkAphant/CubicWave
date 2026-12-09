"""Portal Keystone Activation Plinth 680x680x1280 mm seated at z=0: tapered rock pedestal with four brass prongs gripping a rotating light octahedral keystone."""
import sand3d as s3d

ROCK = ("rock", "#545860")
BRASS = ("brass", "#D8A84E")
LIGHT = ("light", "#C458FF")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("plinth_foot", 680, 120), *ROCK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("plinth_taper", 520, 760, d2=320), *ROCK), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("plinth_cap", 380, 80), *ROCK), z=880))
        parts.append(s3d.at(s3d.material(s3d.cylinder("keystone_core", 180, 220), *LIGHT), z=1060))
        parts.append(s3d.at(s3d.material(s3d.cone("keystone_crown", 220, 120, d2=40), *LIGHT), z=1160))
    for i in range(4):
        parts.append(s3d.at(s3d.material(s3d.box(f"prong_{i}", 48, 48, 340), *BRASS), x=0, y=150, z=960, rz=i * 90))
    return s3d.assembly("arcane_portal_keystone_plinth", *parts)
