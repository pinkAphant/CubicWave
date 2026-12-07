"""Wasteland wooden utility-pole ham-radio antenna rig (1200x1200x4600mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#6E5238")
ACCENT = ("painted_metal", "#5A6066")
CONCRETE = ("concrete", "#787A74")
STEEL = ("steel", "#2E3238")
BEACON = ("light", "#FFD242")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("foundation_pad", 1200, 1200, 260), *CONCRETE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("transceiver_box", 680, 520, 740), *MAIN), y=240, z=260))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("main_pole", 190, 4240), *MAIN), z=260))
    parts.append(s3d.at(s3d.material(s3d.box("crossarm_1", 1360, 76, 76), *ACCENT), z=3700))
    parts.append(s3d.at(s3d.material(s3d.box("crossarm_2", 980, 68, 68), *ACCENT), z=4080))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("tip_beacon", 130), *BEACON), z=4460))
    return s3d.assembly("radio_tower_ham_woodpole", *parts)
