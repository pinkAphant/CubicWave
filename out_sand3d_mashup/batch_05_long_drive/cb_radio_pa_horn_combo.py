"""Compact off-road CB radio paired with a rectangular external PA horn loudspeaker (360x225x145 mm)."""
import sand3d as s3d

BLACK = ("plastic", "#24262A")
GREY = ("painted_metal", "#7C8288")
CHROME = ("chrome", "#C6CDD4")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("cb_unit", 175, 200, 58), *BLACK), x=-85, z=0))
    # External PA horn speaker on mounting bracket
    parts.append(s3d.at(s3d.material(s3d.box("horn_foot", 95, 48, 12), *GREY), x=95, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("horn_arm_l", 12, 36, 75), *GREY), x=52, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("horn_arm_r", 12, 36, 75), *GREY), x=138, z=12))
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cone("pa_bell", 135, 115, d2=46), *GREY), x=95, y=15, z=84, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pa_driver", 62, 54), *BLACK), x=95, y=75, z=84, rx=90))
    asm = s3d.assembly("cb_radio_pa_horn_combo", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
