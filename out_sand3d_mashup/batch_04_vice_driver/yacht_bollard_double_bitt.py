"""Twin-horn double-bitt pier mooring bollard with coiled rope (820x360x580mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#343A40")
ACC = ("painted_metal", "#D4B483")
TRIM = ("chrome", "#A4AEB8")
ROPE = ("fabric", "#C8A97E")
STEEL = ("steel", "#262A30")


def build():
    parts = []
    # Twin-horn double-bitt marina bollard with rope wrap
    parts.append(s3d.material(s3d.box("base_plate_1", 820, 360, 56), *BODY))
    parts.append(s3d.at(s3d.material(s3d.cylinder("bitt_post_2", 180, 480), *BODY), x=-240, z=56))
    parts.append(s3d.at(s3d.material(s3d.cylinder("bitt_cap_3", 230, 56), *BODY), x=-240, z=520))
    parts.append(s3d.at(s3d.material(s3d.cylinder("bitt_post_4", 180, 480), *BODY), x=240, z=56))
    parts.append(s3d.at(s3d.material(s3d.cylinder("bitt_cap_5", 230, 56), *BODY), x=240, z=520))
    parts.append(s3d.at(s3d.material(s3d.cylinder("cross_bar_6", 90, 560), *BODY), z=280, ry=90))
    parts.append(s3d.at(s3d.material(s3d.torus("rope_loop_7", 210, 34), *ROPE), x=-240, z=110))
    parts.append(s3d.at(s3d.material(s3d.torus("rope_loop_8", 210, 34), *ROPE), x=-240, z=164))
    parts.append(s3d.at(s3d.material(s3d.torus("rope_loop_9", 210, 34), *ROPE), x=-240, z=218))
    return s3d.assembly("yacht_bollard_double_bitt", *parts)
