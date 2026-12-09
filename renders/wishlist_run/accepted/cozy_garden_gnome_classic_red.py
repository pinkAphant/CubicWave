"""Classic painted ceramic garden gnome with tall red pointed hat and white beard (180x160x380 mm)."""
import sand3d as s3d

CERAMIC = ("ceramic", "#1F5E3B")
HAT_RED = ("ceramic", "#D42626")
BEARD = ("snow", "#F6F6F2")
SKIN = ("birch", "#F2C5A5")
IRON = ("steel", "#2A2E34")


def build():
    parts = []
    with s3d.facets(8):
        # Flared ceramic base & tunic
        parts.append(s3d.at(s3d.material(s3d.cylinder("gnome_base", 140, 24), *CERAMIC), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("gnome_tunic", 136, 150, d2=76), *CERAMIC), z=24))
        # Beard & nose
        parts.append(s3d.at(s3d.material(s3d.cone("gnome_beard", 76, 110, d2=16), *BEARD), y=-28, z=95))
        parts.append(s3d.at(s3d.material(s3d.sphere("gnome_nose", 36), *SKIN), y=-42, z=168))
        # Tall red pointed hat
        parts.append(s3d.at(s3d.material(s3d.cone("gnome_hat", 104, 210, d2=12), *HAT_RED), z=170))
    # Lantern held at side
    parts.append(s3d.at(s3d.material(s3d.box("lantern_body", 44, 44, 56), *IRON), x=72, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("lantern_glow", 30, 30, 36), "light", "#FFCC52"), x=72, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("lantern_handle", 12, 12, 34), *IRON), x=72, z=166))
    return s3d.assembly("cozy_garden_gnome_classic_red", *parts)
