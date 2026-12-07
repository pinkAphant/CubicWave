"""Brutalist chamfered concrete curb-box with leaning sabal palm (1280x1280x3500mm)."""
import sand3d as s3d

POT = ("concrete", "#969B9E")
TRIM = ("painted_metal", "#5A6066")
SOIL = ("soil", "#4B382A")
BARK = ("bark", "#70533A")
LEAF = ("leaf", "#2C7332")
COCONUT = ("bark", "#5B3A1E")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("base_1", 1280, 1280, 520), *POT))
    parts.append(s3d.at(s3d.material(s3d.box("collar_2", 1160, 1160, 160), *TRIM), z=520))
    parts.append(s3d.at(s3d.material(s3d.box("soil_bed_3", 1040, 1040, 70), *SOIL), z=620))
    # Segmented palm trunk, coconuts, and radiating fronds
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_4", 220, 480, d2=204), *BARK), z=670, ry=2))
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_5", 202, 480, d2=186), *BARK), x=15, z=1119, ry=5))
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_6", 184, 480, d2=168), *BARK), x=54, z=1568, ry=8))
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_7", 166, 480, d2=150), *BARK), x=117, z=2013, ry=11))
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_8", 148, 480, d2=132), *BARK), x=203, z=2455, ry=14))
        parts.append(s3d.at(s3d.material(s3d.sphere("coconut_9", 115), *COCONUT), x=402, z=2821))
        parts.append(s3d.at(s3d.material(s3d.sphere("coconut_10", 115), *COCONUT), x=267, y=77, z=2821))
        parts.append(s3d.at(s3d.material(s3d.sphere("coconut_11", 115), *COCONUT), x=267, y=-77, z=2821))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_12", 640, 190, 28), *LEAF), x=110, y=194, z=2951, ry=-20, rz=136))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_13", 520, 140, 24), *LEAF), x=-176, y=472, z=2851, ry=26, rz=136))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_14", 640, 190, 28), *LEAF), x=34, y=-34, z=2951, ry=-20, rz=187))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_15", 520, 140, 24), *LEAF), x=-362, y=-82, z=2851, ry=26, rz=187))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_16", 640, 190, 28), *LEAF), x=163, y=-237, z=2951, ry=-20, rz=238))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_17", 520, 140, 24), *LEAF), x=-48, y=-576, z=2851, ry=26, rz=238))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_18", 640, 190, 28), *LEAF), x=408, y=-263, z=2951, ry=-20, rz=290))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_19", 520, 140, 24), *LEAF), x=544, y=-638, z=2851, ry=26, rz=290))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_20", 640, 190, 28), *LEAF), x=577, y=-91, z=2951, ry=-20, rz=341))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_21", 520, 140, 24), *LEAF), x=955, y=-221, z=2851, ry=26, rz=341))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_22", 640, 190, 28), *LEAF), x=547, y=152, z=2951, ry=-20, rz=393))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_23", 520, 140, 24), *LEAF), x=882, y=370, z=2851, ry=26, rz=393))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_24", 640, 190, 28), *LEAF), x=341, y=278, z=2951, ry=-20, rz=444))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_25", 520, 140, 24), *LEAF), x=383, y=676, z=2851, ry=26, rz=444))
    return s3d.assembly("palm_planter_brutalist_curb", *parts)
