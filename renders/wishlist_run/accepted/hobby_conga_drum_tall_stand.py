"""Tall coopered-oak conga drum in a ring floor stand (360x360x920 mm)."""
import sand3d as s3d

OAK = ("oak", "#8C4A24")
CHROME = ("chrome", "#D8DEE6")
FABRIC = ("fabric", "#F2EAD8")
STEEL = ("steel", "#23262C")


def build():
    with s3d.facets(12):
        # Tripod cradle legs (z=0..220)
        parts = []
        for i, (lx, ly) in enumerate(((0, -150), (-130, 75), (130, 75))):
            parts.append(s3d.at(s3d.material(s3d.box("cradle_leg_%d" % i, 24, 24, 220), *STEEL), x=lx, y=ly, z=0))
        # Ring cradle hoop
        parts.append(s3d.at(s3d.material(s3d.torus("cradle_hoop", 290, 20), *STEEL), z=200))

        # Barrel shell (z=220..860)
        parts.append(s3d.at(s3d.material(s3d.cylinder("barrel_shell", 320, 640), *OAK), z=220))
        # Chrome belly bands
        parts.append(s3d.at(s3d.material(s3d.cylinder("band_top", 336, 24), *CHROME), z=800))
        parts.append(s3d.at(s3d.material(s3d.cylinder("band_mid", 336, 24), *CHROME), z=520))
        parts.append(s3d.at(s3d.material(s3d.cylinder("band_bot", 336, 24), *CHROME), z=240))
        # Fabric drumhead (z=860..920)
        parts.append(s3d.at(s3d.material(s3d.cylinder("drumhead", 360, 60), *FABRIC), z=860))
    return s3d.assembly("hobby_conga_drum_tall_stand", *parts)
