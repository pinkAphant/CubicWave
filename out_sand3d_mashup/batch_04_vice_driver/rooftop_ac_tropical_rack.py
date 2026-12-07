"""Sun-shielded tropical rooftop twin-compressor AC rack (1960x980x1340mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#B8C0C8")
DARK = ("steel", "#343A40")
ACC = ("aluminium", "#F4A261")
COPPER = ("copper", "#B87333")


def build():
    parts = []
    # Square rooftop AC unit with top exhaust fan and service disconnect
    parts.append(s3d.material(s3d.box("curb_1", 1800, 820, 80), *DARK))
    parts.append(s3d.at(s3d.material(s3d.box("housing_2", 1860, 880, 860), *BODY), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("louver_f_3", 1720, 24, 34), *DARK), y=-446, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("louver_b_4", 1720, 24, 34), *DARK), y=446, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("louver_f_5", 1720, 24, 34), *DARK), y=-446, z=310))
    parts.append(s3d.at(s3d.material(s3d.box("louver_b_6", 1720, 24, 34), *DARK), y=446, z=310))
    parts.append(s3d.at(s3d.material(s3d.box("louver_f_7", 1720, 24, 34), *DARK), y=-446, z=440))
    parts.append(s3d.at(s3d.material(s3d.box("louver_b_8", 1720, 24, 34), *DARK), y=446, z=440))
    parts.append(s3d.at(s3d.material(s3d.box("louver_f_9", 1720, 24, 34), *DARK), y=-446, z=570))
    parts.append(s3d.at(s3d.material(s3d.box("louver_b_10", 1720, 24, 34), *DARK), y=446, z=570))
    parts.append(s3d.at(s3d.material(s3d.box("louver_f_11", 1720, 24, 34), *DARK), y=-446, z=700))
    parts.append(s3d.at(s3d.material(s3d.box("louver_b_12", 1720, 24, 34), *DARK), y=446, z=700))
    parts.append(s3d.at(s3d.material(s3d.cylinder("top_fan_13", 560, 90), *DARK), z=940))
    parts.append(s3d.at(s3d.material(s3d.torus("fan_ring_14", 560, 24), *ACC), z=1020))
    parts.append(s3d.at(s3d.material(s3d.box("disconnect_15", 160, 100, 220), *DARK), x=1010, z=340))
    parts.append(s3d.at(s3d.material(s3d.box("shade_post_16", 56, 56, 440), *DARK), x=-880, z=940))
    parts.append(s3d.at(s3d.material(s3d.box("shade_post_17", 56, 56, 440), *DARK), x=880, z=940))
    parts.append(s3d.at(s3d.material(s3d.box("sun_shield_18", 2100, 1120, 50), *ACC), z=1360, rx=-8))
    return s3d.assembly("rooftop_ac_tropical_rack", *parts)
