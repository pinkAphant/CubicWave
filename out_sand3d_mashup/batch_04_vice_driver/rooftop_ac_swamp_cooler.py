"""Louvered sheet-metal evaporative swamp cooler on curb stand (1040x1040x1180mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#A8B0B8")
DARK = ("steel", "#5C646C")
ACC = ("aluminium", "#D0D6DC")
COPPER = ("copper", "#B87333")


def build():
    parts = []
    # Square rooftop AC unit with top exhaust fan and service disconnect
    parts.append(s3d.material(s3d.box("curb_1", 820, 820, 80), *DARK))
    parts.append(s3d.at(s3d.material(s3d.box("housing_2", 880, 880, 1080), *BODY), z=80))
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
    parts.append(s3d.at(s3d.material(s3d.cylinder("top_fan_13", 560, 90), *DARK), z=1160))
    parts.append(s3d.at(s3d.material(s3d.torus("fan_ring_14", 560, 24), *ACC), z=1240))
    parts.append(s3d.at(s3d.material(s3d.box("disconnect_15", 160, 100, 220), *DARK), x=520, z=340))
    return s3d.assembly("rooftop_ac_swamp_cooler", *parts)
