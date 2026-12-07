"""Solar-powered remote desert repeater radio pole (1400x1200x4100mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#565E64")
ACCENT = ("painted_metal", "#284B7A")
CONCRETE = ("concrete", "#787A74")
STEEL = ("steel", "#2E3238")
BEACON = ("light", "#62F2FF")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("foundation_pad", 1400, 1200, 260), *CONCRETE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("transceiver_box", 680, 520, 740), *MAIN), y=240, z=260))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("main_pole", 190, 3740), *MAIN), z=260))
    parts.append(s3d.at(s3d.material(s3d.box("crossarm_1", 1360, 76, 76), *ACCENT), z=3200))
    parts.append(s3d.at(s3d.material(s3d.box("crossarm_2", 980, 68, 68), *ACCENT), z=3580))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("tip_beacon", 130), *BEACON), z=3960))
    return s3d.assembly("radio_tower_solar_repeater", *parts)
