"""Compact dual-fan split-system outdoor AC unit on rooftop sleepers (1080x440x1120mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#D8DCE0")
DARK = ("steel", "#262A30")
ACC = ("aluminium", "#8E969E")
COPPER = ("copper", "#B87333")


def build():
    parts = []
    # Slim vertical dual-fan split-system outdoor condenser on sleepers
    parts.append(s3d.at(s3d.material(s3d.box("sleeper_1", 140, 440, 90), *DARK), x=-380))
    parts.append(s3d.at(s3d.material(s3d.box("sleeper_2", 140, 440, 90), *DARK), x=380))
    parts.append(s3d.at(s3d.material(s3d.box("casing_3", 1040, 380, 1020), *BODY), z=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("fan_cut_4", 340, 24), *DARK), x=-160, y=-192, z=360, rx=90))
    parts.append(s3d.at(s3d.material(s3d.torus("grille_5", 340, 18), *ACC), x=-160, y=-200, z=360, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("fan_cut_6", 340, 24), *DARK), x=-160, y=-192, z=820, rx=90))
    parts.append(s3d.at(s3d.material(s3d.torus("grille_7", 340, 18), *ACC), x=-160, y=-200, z=820, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("valve_box_8", 160, 140, 220), *DARK), x=540, z=220))
    parts.append(s3d.at(s3d.material(s3d.cylinder("pipe1_9", 26, 280), *COPPER), x=560, y=-40, z=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("pipe2_10", 26, 280), *COPPER), x=560, y=40, z=90))
    return s3d.assembly("rooftop_ac_split_curb", *parts)
