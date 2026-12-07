"""Cylindrical heavy-bass subwoofer tube-style 90s boombox (680x250x290mm)."""
import sand3d as s3d

BODY = ("plastic", "#262A32")
TRIM = ("painted_metal", "#FF4B5C")
ACC = ("painted_metal", "#CED4DA")
VU = ("light", "#00E5FF")
CONE = ("rubber", "#181B20")
STEEL = ("steel", "#282C34")


def build():
    parts = []
    # Cylindrical bass-tube boombox body with end-cap woofers and carry handle
    parts.append(s3d.at(s3d.material(s3d.box("foot_l_1", 90, 200, 36), *STEEL), x=-210))
    parts.append(s3d.at(s3d.material(s3d.box("foot_r_2", 90, 200, 36), *STEEL), x=210))
    parts.append(s3d.at(s3d.material(s3d.cylinder("tube_body_3", 240, 640), *BODY), z=148, ry=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("end_ring_4", 248, 28), *TRIM), x=-320, z=148, ry=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("end_sub_5", 190, 34), *CONE), x=-320, z=148, ry=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("end_ring_6", 248, 28), *TRIM), x=320, z=148, ry=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("end_sub_7", 190, 34), *CONE), x=320, z=148, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("ctrl_bay_8", 220, 50, 120), *STEEL), y=-108, z=90))
    parts.append(s3d.at(s3d.material(s3d.box("vu_bar_9", 160, 20, 44), *VU), y=-124, z=156))
    parts.append(s3d.at(s3d.material(s3d.box("h_post_10", 32, 32, 70), *TRIM), x=-170, z=250))
    parts.append(s3d.at(s3d.material(s3d.box("h_post_11", 32, 32, 70), *TRIM), x=170, z=250))
    parts.append(s3d.at(s3d.material(s3d.box("handle_bar_12", 372, 34, 30), *TRIM), z=305))
    return s3d.assembly("boombox_subwoofer_tube", *parts)
