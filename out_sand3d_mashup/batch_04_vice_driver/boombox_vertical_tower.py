"""Tall vertical-stack portable street-party boombox (440x240x580mm)."""
import sand3d as s3d

BODY = ("plastic", "#1E2430")
TRIM = ("painted_metal", "#FF5DA2")
ACC = ("painted_metal", "#38E8FF")
VU = ("light", "#FFE45E")
CONE = ("rubber", "#181B20")
STEEL = ("steel", "#282C34")


def build():
    parts = []
    # Vertical-stack portable street-party boombox
    parts.append(s3d.material(s3d.box("chassis_1", 440, 240, 510), *BODY))
    parts.append(s3d.at(s3d.material(s3d.cylinder("woofer_b_2", 260, 26), *CONE), y=-118, z=160, rx=90))
    parts.append(s3d.at(s3d.material(s3d.torus("ring_b_3", 260, 22), *TRIM), y=-124, z=160, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("woofer_t_4", 160, 26), *CONE), y=-118, z=380, rx=90))
    parts.append(s3d.at(s3d.material(s3d.torus("ring_t_5", 160, 18), *ACC), y=-124, z=380, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("deck_top_6", 380, 40, 90), *STEEL), y=-112, z=430))
    parts.append(s3d.at(s3d.material(s3d.box("vu_strip_7", 320, 20, 36), *VU), y=-124, z=460))
    parts.append(s3d.at(s3d.material(s3d.box("h_arm_8", 32, 34, 65), *STEEL), x=-140, z=510))
    parts.append(s3d.at(s3d.material(s3d.box("h_arm_9", 32, 34, 65), *STEEL), x=140, z=510))
    parts.append(s3d.at(s3d.material(s3d.box("h_bar_10", 312, 36, 28), *TRIM), z=565))
    return s3d.assembly("boombox_vertical_tower", *parts)
