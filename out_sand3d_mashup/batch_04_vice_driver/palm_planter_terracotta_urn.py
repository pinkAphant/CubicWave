"""Stepped terracotta plaza urn with compact fan palm (1150x1150x2700mm)."""
import sand3d as s3d

POT = ("ceramic", "#C86D4A")
TRIM = ("painted_metal", "#E69E73")
SOIL = ("soil", "#4B382A")
BARK = ("bark", "#73543A")
LEAF = ("leaf", "#36853A")
COCONUT = ("bark", "#5B3A1E")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("urn_foot_1", 680, 180), *POT))
        parts.append(s3d.at(s3d.material(s3d.cone("urn_belly_2", 720, 480, d2=1120), *POT), z=180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("urn_rim_3", 1150, 110), *TRIM), z=660))
        parts.append(s3d.at(s3d.material(s3d.cylinder("soil_bed_4", 940, 60), *SOIL), z=710))
    # Segmented palm trunk, coconuts, and radiating fronds
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_5", 220, 320, d2=204), *BARK), z=750))
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_6", 202, 320, d2=186), *BARK), z=1040, ry=1))
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_7", 184, 320, d2=168), *BARK), x=5, z=1329, ry=2))
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_8", 166, 320, d2=150), *BARK), x=15, z=1619, ry=3))
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_9", 148, 320, d2=132), *BARK), x=30, z=1909, ry=4))
        parts.append(s3d.at(s3d.material(s3d.sphere("coconut_10", 115), *COCONUT), x=140, z=2128))
        parts.append(s3d.at(s3d.material(s3d.sphere("coconut_11", 115), *COCONUT), x=5, y=77, z=2128))
        parts.append(s3d.at(s3d.material(s3d.sphere("coconut_12", 115), *COCONUT), x=5, y=-77, z=2128))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_13", 640, 190, 28), *LEAF), x=282, y=156, z=2258, ry=-20, rz=34))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_14", 520, 140, 24), *LEAF), x=614, y=380, z=2158, ry=26, rz=34))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_15", 640, 190, 28), *LEAF), x=104, y=274, z=2258, ry=-20, rz=79))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_16", 520, 140, 24), *LEAF), x=180, y=667, z=2158, ry=26, rz=79))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_17", 640, 190, 28), *LEAF), x=-105, y=232, z=2258, ry=-20, rz=124))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_18", 520, 140, 24), *LEAF), x=-329, y=563, z=2158, ry=26, rz=124))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_19", 640, 190, 28), *LEAF), x=-224, y=53, z=2258, ry=-20, rz=169))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_20", 520, 140, 24), *LEAF), x=-616, y=129, z=2158, ry=26, rz=169))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_21", 640, 190, 28), *LEAF), x=-181, y=-156, z=2258, ry=-20, rz=214))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_22", 520, 140, 24), *LEAF), x=-513, y=-380, z=2158, ry=26, rz=214))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_23", 640, 190, 28), *LEAF), x=-2, y=-274, z=2258, ry=-20, rz=259))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_24", 520, 140, 24), *LEAF), x=-79, y=-667, z=2158, ry=26, rz=259))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_25", 640, 190, 28), *LEAF), x=207, y=-232, z=2258, ry=-20, rz=304))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_26", 520, 140, 24), *LEAF), x=430, y=-563, z=2158, ry=26, rz=304))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_27", 640, 190, 28), *LEAF), x=325, y=-53, z=2258, ry=-20, rz=349))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_28", 520, 140, 24), *LEAF), x=718, y=-129, z=2158, ry=26, rz=349))
    return s3d.assembly("palm_planter_terracotta_urn", *parts)
