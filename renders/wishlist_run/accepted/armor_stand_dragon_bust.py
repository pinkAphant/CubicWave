"""Dragon-Scale Armor Bust 580x460x1180 mm seated at z=0."""
import sand3d as s3d

MARBLE = ("marble", "#DCD8CE")
CRIMSON = ("painted_metal", "#981C24")
BRASS = ("brass", "#E2B44C")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_base", 460, 120), *MARBLE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_shaft", 280, 520), *MARBLE), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_cap", 420, 80), *MARBLE), z=640))
        parts.append(s3d.at(s3d.material(s3d.cone("armor_torso", 340, 380, d2=260), *CRIMSON), z=720))
        parts.append(s3d.at(s3d.material(s3d.cylinder("gorget_collar", 240, 60), *BRASS), z=1080))
        parts.append(s3d.at(s3d.material(s3d.sphere("helm_crown", 220), *CRIMSON), z=1100))
        parts.append(s3d.at(s3d.material(s3d.cone("horn_left", 60, 160, d2=10), *BRASS), x=-120, z=1140, ry=-20))
        parts.append(s3d.at(s3d.material(s3d.cone("horn_right", 60, 160, d2=10), *BRASS), x=120, z=1140, ry=20))
        parts.append(s3d.at(s3d.material(s3d.sphere("pauldron_left", 180), *CRIMSON), x=-200, z=940))
        parts.append(s3d.at(s3d.material(s3d.sphere("pauldron_right", 180), *CRIMSON), x=200, z=940))
    return s3d.assembly("armor_stand_dragon_bust", *parts)
