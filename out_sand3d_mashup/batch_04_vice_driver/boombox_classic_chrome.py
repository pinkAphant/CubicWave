"""Classic 80s twin-woofer silver-chrome ghettoblaster boombox (680x190x380mm)."""
import sand3d as s3d

BODY = ("brushed_steel", "#C8D0D8")
TRIM = ("chrome", "#22262C")
ACC = ("painted_metal", "#D62828")
VU = ("light", "#38E8FF")
CONE = ("rubber", "#181B20")
STEEL = ("steel", "#282C34")


def build():
    parts = []
    # Boombox main chassis, speaker woofers, cassette bay, handle, and antenna
    parts.append(s3d.at(s3d.material(s3d.box("rubber_foot_1", 70, 150, 18), *CONE), x=-270))
    parts.append(s3d.at(s3d.material(s3d.box("rubber_foot_2", 70, 150, 18), *CONE), x=270))
    parts.append(s3d.at(s3d.material(s3d.box("chassis_3", 680, 200, 310), *BODY), z=18))
    parts.append(s3d.at(s3d.material(s3d.cylinder("woofer_4", 180, 24), *CONE), x=-215, y=-98, z=163, rx=90))
    parts.append(s3d.at(s3d.material(s3d.torus("spk_ring_5", 180, 20), *TRIM), x=-215, y=-106, z=163, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("woofer_6", 180, 24), *CONE), x=215, y=-98, z=163, rx=90))
    parts.append(s3d.at(s3d.material(s3d.torus("spk_ring_7", 180, 20), *TRIM), x=215, y=-106, z=163, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("cassette_bay_8", 170, 26, 115), *STEEL), y=-104, z=52))
    parts.append(s3d.at(s3d.material(s3d.box("tuner_band_9", 220, 22, 54), *VU), y=-104, z=234))
    parts.append(s3d.at(s3d.material(s3d.cylinder("knob_10", 28, 22), *ACC), x=-60, y=-108, z=193, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("knob_11", 28, 22), *ACC), y=-108, z=193, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("knob_12", 28, 22), *ACC), x=60, y=-108, z=193, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("handle_arm_13", 34, 38, 68), *TRIM), x=-230, z=328))
    parts.append(s3d.at(s3d.material(s3d.box("handle_arm_14", 34, 38, 68), *TRIM), x=230, z=328))
    parts.append(s3d.at(s3d.material(s3d.box("handle_grip_15", 494, 42, 32), *TRIM), z=386))
    parts.append(s3d.at(s3d.material(s3d.cylinder("antenna_16", 10, 300), *TRIM), x=280, y=60, z=328, ry=18))
    return s3d.assembly("boombox_classic_chrome", *parts)
