"""Open-top yellow industrial roll-off construction skip container (2800x1640x1320mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#D4A017")
LID = ("steel", "#2B3038")
ACC = ("painted_metal", "#E63946")
STEEL = ("steel", "#262A30")
RUBBER = ("rubber", "#16191E")


def build():
    parts = []
    # Open-top industrial construction roll-off skip with vertical side ribs
    parts.append(s3d.at(s3d.material(s3d.box("skid_rail_1", 2760, 120, 140), *STEEL), y=-560))
    parts.append(s3d.at(s3d.material(s3d.box("skid_rail_2", 2760, 120, 140), *STEEL), y=560))
    parts.append(s3d.at(s3d.material(s3d.box("floor_3", 2720, 1580, 80), *BODY), z=140))
    parts.append(s3d.at(s3d.material(s3d.box("side_wall_4", 2720, 60, 1080), *BODY), y=-760, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("side_wall_5", 2720, 60, 1080), *BODY), y=760, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("end_wall_6", 60, 1580, 1080), *BODY), x=-1330, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("end_wall_7", 60, 1580, 1080), *BODY), x=1330, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("rib_f_8", 90, 80, 1040), *ACC), x=-900, y=-780, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("rib_b_9", 90, 80, 1040), *ACC), x=-900, y=780, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("rib_f_10", 90, 80, 1040), *ACC), x=-300, y=-780, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("rib_b_11", 90, 80, 1040), *ACC), x=-300, y=780, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("rib_f_12", 90, 80, 1040), *ACC), x=300, y=-780, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("rib_b_13", 90, 80, 1040), *ACC), x=300, y=780, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("rib_f_14", 90, 80, 1040), *ACC), x=900, y=-780, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("rib_b_15", 90, 80, 1040), *ACC), x=900, y=780, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("rim_top_16", 2800, 1640, 70), *STEEL), z=1260))
    return s3d.assembly("dumpster_bin_rolloff_skip", *parts)
