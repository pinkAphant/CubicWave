"""Tiled pastel turquoise beach-club palm planter with uplights (1360x1360x3400mm)."""
import sand3d as s3d

POT = ("ceramic", "#48C4C8")
TRIM = ("light", "#FFE45E")
SOIL = ("soil", "#4B382A")
BARK = ("bark", "#76583E")
LEAF = ("leaf", "#27823B")
COCONUT = ("bark", "#5B3A1E")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("pot_body_1", 1320, 1320, 640), *POT))
    parts.append(s3d.at(s3d.material(s3d.box("cap_rim_2", 1380, 1380, 80), *POT), z=640))
    parts.append(s3d.at(s3d.material(s3d.cylinder("uplight_3", 110, 60), *TRIM), x=-460, y=-460, z=700))
    parts.append(s3d.at(s3d.material(s3d.cylinder("uplight_4", 110, 60), *TRIM), x=460, y=-460, z=700))
    parts.append(s3d.at(s3d.material(s3d.box("soil_bed_5", 1160, 1160, 60), *SOIL), z=670))
    # Segmented palm trunk, coconuts, and radiating fronds
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_6", 220, 460, d2=204), *BARK), z=710, ry=-1))
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_7", 202, 460, d2=186), *BARK), x=-7, z=1139, ry=-2))
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_8", 184, 460, d2=168), *BARK), x=-22, z=1569, ry=-3))
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_9", 166, 460, d2=150), *BARK), x=-45, z=1999, ry=-4))
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_10", 148, 460, d2=132), *BARK), x=-75, z=2428, ry=-5))
        parts.append(s3d.at(s3d.material(s3d.sphere("coconut_11", 115), *COCONUT), x=-22, z=2786))
        parts.append(s3d.at(s3d.material(s3d.sphere("coconut_12", 115), *COCONUT), x=-157, y=77, z=2786))
        parts.append(s3d.at(s3d.material(s3d.sphere("coconut_13", 115), *COCONUT), x=-157, y=-77, z=2786))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_14", 640, 190, 28), *LEAF), x=-361, y=127, z=2916, ry=-20, rz=153))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_15", 520, 140, 24), *LEAF), x=-718, y=308, z=2816, ry=26, rz=153))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_16", 640, 190, 28), *LEAF), x=-378, y=-86, z=2916, ry=-20, rz=198))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_17", 520, 140, 24), *LEAF), x=-759, y=-210, z=2816, ry=26, rz=198))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_18", 640, 190, 28), *LEAF), x=-239, y=-249, z=2916, ry=-20, rz=243))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_19", 520, 140, 24), *LEAF), x=-421, y=-605, z=2816, ry=26, rz=243))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_20", 640, 190, 28), *LEAF), x=-25, y=-266, z=2916, ry=-20, rz=288))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_21", 520, 140, 24), *LEAF), x=97, y=-646, z=2816, ry=26, rz=288))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_22", 640, 190, 28), *LEAF), x=136, y=-127, z=2916, ry=-20, rz=333))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_23", 520, 140, 24), *LEAF), x=493, y=-308, z=2816, ry=26, rz=333))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_24", 640, 190, 28), *LEAF), x=153, y=86, z=2916, ry=-20, rz=378))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_25", 520, 140, 24), *LEAF), x=534, y=210, z=2816, ry=26, rz=378))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_26", 640, 190, 28), *LEAF), x=14, y=249, z=2916, ry=-20, rz=423))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_27", 520, 140, 24), *LEAF), x=196, y=605, z=2816, ry=26, rz=423))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_28", 640, 190, 28), *LEAF), x=-199, y=266, z=2916, ry=-20, rz=468))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_29", 520, 140, 24), *LEAF), x=-322, y=646, z=2816, ry=26, rz=468))
    return s3d.assembly("palm_planter_mosaic_club", *parts)
