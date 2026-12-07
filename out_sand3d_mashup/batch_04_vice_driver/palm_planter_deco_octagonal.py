"""Octagonal art-deco concrete palm planter with curved royal palm (1400x1400x3600mm)."""
import sand3d as s3d

POT = ("concrete", "#E2D9C8")
TRIM = ("painted_metal", "#F4A6A6")
SOIL = ("soil", "#4B382A")
BARK = ("bark", "#7A5B3E")
LEAF = ("leaf", "#2E7D32")
COCONUT = ("bark", "#5B3A1E")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("pot_base_1", 1280, 620), *POT))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pot_lip_2", 1400, 120), *TRIM), z=620))
        parts.append(s3d.at(s3d.material(s3d.cylinder("soil_bed_3", 1140, 80), *SOIL), z=660))
    # Segmented palm trunk, coconuts, and radiating fronds
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_4", 220, 470, d2=204), *BARK), z=720, ry=1))
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_5", 202, 470, d2=186), *BARK), x=7, z=1159, ry=3))
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_6", 184, 470, d2=168), *BARK), x=30, z=1599, ry=4))
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_7", 166, 470, d2=150), *BARK), x=61, z=2038, ry=6))
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_8", 148, 470, d2=132), *BARK), x=107, z=2475, ry=8))
        parts.append(s3d.at(s3d.material(s3d.sphere("coconut_9", 115), *COCONUT), x=258, z=2841))
        parts.append(s3d.at(s3d.material(s3d.sphere("coconut_10", 115), *COCONUT), x=123, y=77, z=2841))
        parts.append(s3d.at(s3d.material(s3d.sphere("coconut_11", 115), *COCONUT), x=123, y=-77, z=2841))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_12", 640, 190, 28), *LEAF), x=448, z=2971, ry=-20))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_13", 520, 140, 24), *LEAF), x=848, z=2871, ry=26))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_14", 640, 190, 28), *LEAF), x=344, y=217, z=2971, ry=-20, rz=51))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_15", 520, 140, 24), *LEAF), x=596, y=528, z=2871, ry=26, rz=51))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_16", 640, 190, 28), *LEAF), x=110, y=273, z=2971, ry=-20, rz=102))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_17", 520, 140, 24), *LEAF), x=27, y=665, z=2871, ry=26, rz=102))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_18", 640, 190, 28), *LEAF), x=-83, y=122, z=2971, ry=-20, rz=154))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_19", 520, 140, 24), *LEAF), x=-442, y=298, z=2871, ry=26, rz=154))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_20", 640, 190, 28), *LEAF), x=-85, y=-118, z=2971, ry=-20, rz=205))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_21", 520, 140, 24), *LEAF), x=-447, y=-287, z=2871, ry=26, rz=205))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_22", 640, 190, 28), *LEAF), x=105, y=-272, z=2971, ry=-20, rz=257))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_23", 520, 140, 24), *LEAF), x=15, y=-662, z=2871, ry=26, rz=257))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_24", 640, 190, 28), *LEAF), x=341, y=-220, z=2971, ry=-20, rz=308))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_25", 520, 140, 24), *LEAF), x=587, y=-535, z=2871, ry=26, rz=308))
    return s3d.assembly("palm_planter_deco_octagonal", *parts)
