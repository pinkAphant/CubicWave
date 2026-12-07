"""Heavy-duty steel-caged vandal-proof alley AC condenser unit (1060x960x1080mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#8C949C")
DARK = ("steel", "#262A30")
ACC = ("aluminium", "#E63946")
COPPER = ("copper", "#B87333")


def build():
    parts = []
    # Square rooftop AC unit with top exhaust fan and service disconnect
    parts.append(s3d.material(s3d.box("curb_1", 820, 820, 80), *DARK))
    parts.append(s3d.at(s3d.material(s3d.box("housing_2", 880, 880, 860), *BODY), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("louver_f_3", 740, 24, 34), *DARK), y=-446, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("louver_b_4", 740, 24, 34), *DARK), y=446, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("louver_f_5", 740, 24, 34), *DARK), y=-446, z=310))
    parts.append(s3d.at(s3d.material(s3d.box("louver_b_6", 740, 24, 34), *DARK), y=446, z=310))
    parts.append(s3d.at(s3d.material(s3d.box("louver_f_7", 740, 24, 34), *DARK), y=-446, z=440))
    parts.append(s3d.at(s3d.material(s3d.box("louver_b_8", 740, 24, 34), *DARK), y=446, z=440))
    parts.append(s3d.at(s3d.material(s3d.box("louver_f_9", 740, 24, 34), *DARK), y=-446, z=570))
    parts.append(s3d.at(s3d.material(s3d.box("louver_b_10", 740, 24, 34), *DARK), y=446, z=570))
    parts.append(s3d.at(s3d.material(s3d.box("louver_f_11", 740, 24, 34), *DARK), y=-446, z=700))
    parts.append(s3d.at(s3d.material(s3d.box("louver_b_12", 740, 24, 34), *DARK), y=446, z=700))
    parts.append(s3d.at(s3d.material(s3d.cylinder("top_fan_13", 560, 90), *DARK), z=940))
    parts.append(s3d.at(s3d.material(s3d.torus("fan_ring_14", 560, 24), *ACC), z=1020))
    parts.append(s3d.at(s3d.material(s3d.box("disconnect_15", 160, 100, 220), *DARK), x=520, z=340))
    parts.append(s3d.at(s3d.material(s3d.box("cage_post_16", 44, 44, 1020), *DARK), x=-500, y=-460))
    parts.append(s3d.at(s3d.material(s3d.box("cage_post_17", 44, 44, 1020), *DARK), x=-500, y=460))
    parts.append(s3d.at(s3d.material(s3d.box("cage_post_18", 44, 44, 1020), *DARK), x=500, y=-460))
    parts.append(s3d.at(s3d.material(s3d.box("cage_post_19", 44, 44, 1020), *DARK), x=500, y=460))
    parts.append(s3d.at(s3d.material(s3d.box("cage_top_20", 1040, 960, 36), *DARK), z=1010))
    return s3d.assembly("rooftop_ac_caged_alley", *parts)
