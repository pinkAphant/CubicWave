"""Neon-underlit Ocean Drive square concrete palm planter (1300x1300x3500mm)."""
import sand3d as s3d

POT = ("concrete", "#DED8CE")
TRIM = ("light", "#FF42A8")
SOIL = ("soil", "#4B382A")
BARK = ("bark", "#75593E")
LEAF = ("leaf", "#267A38")
COCONUT = ("bark", "#5B3A1E")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("plinth_1", 1080, 1080, 140), *POT))
    parts.append(s3d.at(s3d.material(s3d.box("neon_strip_2", 1160, 1160, 56), *TRIM), z=140))
    parts.append(s3d.at(s3d.material(s3d.box("pot_body_3", 1300, 1300, 560), *POT), z=196))
    parts.append(s3d.at(s3d.material(s3d.box("soil_bed_4", 1140, 1140, 70), *SOIL), z=700))
    # Segmented palm trunk, coconuts, and radiating fronds
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_5", 220, 460, d2=204), *BARK), z=750, ry=-1))
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_6", 202, 460, d2=186), *BARK), x=-7, z=1179, ry=-2))
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_7", 184, 460, d2=168), *BARK), x=-22, z=1609, ry=-4))
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_8", 166, 460, d2=150), *BARK), x=-52, z=2038, ry=-5))
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_9", 148, 460, d2=132), *BARK), x=-89, z=2466, ry=-7))
        parts.append(s3d.at(s3d.material(s3d.sphere("coconut_10", 115), *COCONUT), x=-52, z=2823))
        parts.append(s3d.at(s3d.material(s3d.sphere("coconut_11", 115), *COCONUT), x=-187, y=77, z=2823))
        parts.append(s3d.at(s3d.material(s3d.sphere("coconut_12", 115), *COCONUT), x=-187, y=-77, z=2823))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_13", 640, 190, 28), *LEAF), x=33, y=217, z=2953, ry=-20, rz=51))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_14", 520, 140, 24), *LEAF), x=285, y=528, z=2853, ry=26, rz=51))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_15", 640, 190, 28), *LEAF), x=-200, y=273, z=2953, ry=-20, rz=102))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_16", 520, 140, 24), *LEAF), x=-283, y=665, z=2853, ry=26, rz=102))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_17", 640, 190, 28), *LEAF), x=-391, y=127, z=2953, ry=-20, rz=153))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_18", 520, 140, 24), *LEAF), x=-748, y=308, z=2853, ry=26, rz=153))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_19", 640, 190, 28), *LEAF), x=-396, y=-118, z=2953, ry=-20, rz=205))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_20", 520, 140, 24), *LEAF), x=-758, y=-287, z=2853, ry=26, rz=205))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_21", 640, 190, 28), *LEAF), x=-210, y=-271, z=2953, ry=-20, rz=256))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_22", 520, 140, 24), *LEAF), x=-306, y=-659, z=2853, ry=26, rz=256))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_23", 640, 190, 28), *LEAF), x=29, y=-220, z=2953, ry=-20, rz=308))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_24", 520, 140, 24), *LEAF), x=276, y=-535, z=2853, ry=26, rz=308))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_25", 640, 190, 28), *LEAF), x=137, y=-4, z=2953, ry=-20, rz=359))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_26", 520, 140, 24), *LEAF), x=537, y=-11, z=2853, ry=26, rz=359))
    return s3d.assembly("palm_planter_neon_promenade", *parts)
