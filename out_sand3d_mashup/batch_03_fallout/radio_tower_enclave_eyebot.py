"""Enclave obsidian-steel high-gain orbital relay spire (1900x1900x5400mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#24282E")
ACCENT = ("painted_metal", "#4E5660")
CONCRETE = ("concrete", "#787A74")
STEEL = ("steel", "#2E3238")
BEACON = ("light", "#38E8FF")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("foundation_pad", 1900, 1900, 260), *CONCRETE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("transceiver_box", 680, 520, 740), *MAIN), y=240, z=260))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast_column", 220, 4840), *MAIN), z=260))
        parts.append(s3d.at(s3d.material(s3d.dome("dish_1", 1120, 320), *ACCENT), y=-220, z=4000, rx=78))
        parts.append(s3d.at(s3d.material(s3d.dome("dish_2", 920, 260), *ACCENT), x=320, y=120, z=3200, ry=-78))
        parts.append(s3d.at(s3d.material(s3d.sphere("top_beacon", 140), *BEACON), z=5080))
    return s3d.assembly("radio_tower_enclave_eyebot", *parts)
