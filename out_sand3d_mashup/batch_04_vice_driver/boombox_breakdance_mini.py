"""Compact breakdance mini-blaster with tall telescopic antenna (520x160x300mm)."""
import sand3d as s3d

BODY = ("plastic", "#D62828")
TRIM = ("chrome", "#CFD6DC")
ACC = ("painted_metal", "#22262C")
VU = ("light", "#FFE156")
CONE = ("rubber", "#181B20")
STEEL = ("steel", "#282C34")


def build():
    parts = []
    # Boombox main chassis, speaker woofers, cassette bay, handle, and antenna
    parts.append(s3d.at(s3d.material(s3d.box("rubber_foot_1", 70, 150, 18), *CONE), x=-190))
    parts.append(s3d.at(s3d.material(s3d.box("rubber_foot_2", 70, 150, 18), *CONE), x=190))
    parts.append(s3d.at(s3d.material(s3d.box("chassis_3", 520, 200, 240), *BODY), z=18))
    parts.append(s3d.at(s3d.material(s3d.cylinder("woofer_4", 135, 24), *CONE), x=-135, y=-98, z=128, rx=90))
    parts.append(s3d.at(s3d.material(s3d.torus("spk_ring_5", 135, 20), *TRIM), x=-135, y=-106, z=128, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("woofer_6", 135, 24), *CONE), x=135, y=-98, z=128, rx=90))
    parts.append(s3d.at(s3d.material(s3d.torus("spk_ring_7", 135, 20), *TRIM), x=135, y=-106, z=128, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("cassette_bay_8", 170, 26, 115), *STEEL), y=-104, z=52))
    parts.append(s3d.at(s3d.material(s3d.box("tuner_band_9", 220, 22, 54), *VU), y=-104, z=164))
    parts.append(s3d.at(s3d.material(s3d.cylinder("knob_10", 28, 22), *ACC), x=-60, y=-108, z=123, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("knob_11", 28, 22), *ACC), y=-108, z=123, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("knob_12", 28, 22), *ACC), x=60, y=-108, z=123, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("handle_arm_13", 34, 38, 68), *TRIM), x=-150, z=258))
    parts.append(s3d.at(s3d.material(s3d.box("handle_arm_14", 34, 38, 68), *TRIM), x=150, z=258))
    parts.append(s3d.at(s3d.material(s3d.box("handle_grip_15", 334, 42, 32), *TRIM), z=316))
    parts.append(s3d.at(s3d.material(s3d.cylinder("antenna_16", 10, 420), *TRIM), x=200, y=60, z=258, ry=18))
    return s3d.assembly("boombox_breakdance_mini", *parts)
