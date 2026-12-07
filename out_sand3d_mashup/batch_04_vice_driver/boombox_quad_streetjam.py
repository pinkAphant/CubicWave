"""Oversized quad-speaker black & gold street-jam boombox (780x220x420mm)."""
import sand3d as s3d

BODY = ("plastic", "#20242A")
TRIM = ("painted_metal", "#D8A84E")
ACC = ("painted_metal", "#FF3E6C")
VU = ("light", "#FFE45E")
CONE = ("rubber", "#181B20")
STEEL = ("steel", "#282C34")


def build():
    parts = []
    # Boombox main chassis, speaker woofers, cassette bay, handle, and antenna
    parts.append(s3d.at(s3d.material(s3d.box("rubber_foot_1", 70, 150, 18), *CONE), x=-310))
    parts.append(s3d.at(s3d.material(s3d.box("rubber_foot_2", 70, 150, 18), *CONE), x=310))
    parts.append(s3d.at(s3d.material(s3d.box("chassis_3", 760, 200, 340), *BODY), z=18))
    parts.append(s3d.at(s3d.material(s3d.cylinder("woofer_4", 180, 24), *CONE), x=-255, y=-98, z=178, rx=90))
    parts.append(s3d.at(s3d.material(s3d.torus("spk_ring_5", 180, 20), *TRIM), x=-255, y=-106, z=178, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("tweeter_6", 74, 22), *ACC), x=-255, y=-98, z=304, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("woofer_7", 180, 24), *CONE), x=255, y=-98, z=178, rx=90))
    parts.append(s3d.at(s3d.material(s3d.torus("spk_ring_8", 180, 20), *TRIM), x=255, y=-106, z=178, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("tweeter_9", 74, 22), *ACC), x=255, y=-98, z=304, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("cassette_bay_10", 170, 26, 115), *STEEL), y=-104, z=52))
    parts.append(s3d.at(s3d.material(s3d.box("tuner_band_11", 220, 22, 54), *VU), y=-104, z=264))
    parts.append(s3d.at(s3d.material(s3d.cylinder("knob_12", 28, 22), *ACC), x=-60, y=-108, z=223, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("knob_13", 28, 22), *ACC), y=-108, z=223, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("knob_14", 28, 22), *ACC), x=60, y=-108, z=223, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("handle_arm_15", 34, 38, 68), *TRIM), x=-270, z=358))
    parts.append(s3d.at(s3d.material(s3d.box("handle_arm_16", 34, 38, 68), *TRIM), x=270, z=358))
    parts.append(s3d.at(s3d.material(s3d.box("handle_grip_17", 574, 42, 32), *TRIM), z=416))
    parts.append(s3d.at(s3d.material(s3d.cylinder("antenna_18", 10, 300), *TRIM), x=320, y=60, z=358, ry=18))
    return s3d.assembly("boombox_quad_streetjam", *parts)
