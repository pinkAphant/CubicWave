"""Cylindrical 80s round turbo-vent rooftop condenser unit (960x960x1020mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#7A828A")
DARK = ("steel", "#22262C")
ACC = ("aluminium", "#C2CAD2")
COPPER = ("copper", "#B87333")


def build():
    parts = []
    # Cylindrical 80s rooftop AC condenser with top exhaust dome
    parts.append(s3d.material(s3d.box("base_pad_1", 940, 940, 80), *DARK))
    parts.append(s3d.at(s3d.material(s3d.cylinder("drum_2", 880, 780), *BODY), z=80))
    parts.append(s3d.at(s3d.material(s3d.torus("louver_ring_3", 895, 18), *DARK), z=180))
    parts.append(s3d.at(s3d.material(s3d.torus("louver_ring_4", 895, 18), *DARK), z=310))
    parts.append(s3d.at(s3d.material(s3d.torus("louver_ring_5", 895, 18), *DARK), z=440))
    parts.append(s3d.at(s3d.material(s3d.torus("louver_ring_6", 895, 18), *DARK), z=570))
    parts.append(s3d.at(s3d.material(s3d.torus("louver_ring_7", 895, 18), *DARK), z=700))
    parts.append(s3d.at(s3d.material(s3d.cylinder("fan_shroud_8", 640, 140), *DARK), z=860))
    parts.append(s3d.at(s3d.material(s3d.cylinder("fan_hub_9", 180, 80), *ACC), z=900))
    parts.append(s3d.at(s3d.material(s3d.box("elec_box_10", 180, 120, 260), *DARK), x=450, z=260))
    return s3d.assembly("rooftop_ac_round_turbo", *parts)
