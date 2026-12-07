"""Vault-Tec blue-and-yellow subterranean surface comms mast (1500x1500x4400mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#2B5282")
ACCENT = ("painted_metal", "#E0B432")
CONCRETE = ("concrete", "#787A74")
STEEL = ("steel", "#2E3238")
BEACON = ("light", "#4AE8FF")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("foundation_pad", 1500, 1500, 260), *CONCRETE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("transceiver_box", 680, 520, 740), *MAIN), y=240, z=260))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast_column", 220, 3840), *MAIN), z=260))
        parts.append(s3d.at(s3d.material(s3d.dome("dish_1", 1120, 320), *ACCENT), y=-220, z=3000, rx=78))
        parts.append(s3d.at(s3d.material(s3d.sphere("top_beacon", 140), *BEACON), z=4080))
    return s3d.assembly("radio_tower_vault_surface", *parts)
