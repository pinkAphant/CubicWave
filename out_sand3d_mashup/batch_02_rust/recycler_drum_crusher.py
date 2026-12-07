"""Hydraulic vertical drum crusher recycler with heavy ram column 1280x1180x2140 mm."""
import sand3d as s3d

FRAME = ("painted_metal", "#9C3B2B")
STEEL = ("steel", "#383D43")
RAM = ("chrome", "#B8C0C8")
LED = ("light", "#FFAA2B")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_anvil", 1280, 1180, 240), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("col_l", 180, 240, 1680), *FRAME), x=-520, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("col_r", 180, 240, 1680), *FRAME), x=520, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("crown_beam", 1280, 420, 240), *FRAME), z=1900))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("hyd_ram", 220, 680), *RAM), z=1220))
    parts.append(s3d.at(s3d.material(s3d.box("crush_platen", 780, 740, 120), *STEEL), z=1100))
    parts.append(s3d.at(s3d.material(s3d.box("ctrl_led", 44, 24, 44), *LED), x=520, y=-140, z=1220))
    return s3d.assembly("recycler_drum_crusher", *parts)
