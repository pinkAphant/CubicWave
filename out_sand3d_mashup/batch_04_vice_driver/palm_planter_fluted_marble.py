"""Fluted cream-marble hotel lobby palm planter pot (1100x1100x2900mm)."""
import sand3d as s3d

POT = ("marble", "#EFECE4")
TRIM = ("brass", "#D8A84E")
SOIL = ("soil", "#4B382A")
BARK = ("bark", "#7A5E42")
LEAF = ("leaf", "#2C7E3B")
COCONUT = ("bark", "#5B3A1E")


def build():
    parts = []
    with s3d.facets(16):
        parts.append(s3d.material(s3d.cylinder("foot_1", 760, 120), *TRIM))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_2", 980, 620), *POT), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("collar_3", 1100, 90), *TRIM), z=740))
        parts.append(s3d.at(s3d.material(s3d.cylinder("soil_bed_4", 880, 60), *SOIL), z=780))
    # Segmented palm trunk, coconuts, and radiating fronds
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_5", 220, 360, d2=204), *BARK), z=820, ry=1))
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_6", 202, 360, d2=186), *BARK), x=5, z=1149, ry=2))
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_7", 184, 360, d2=168), *BARK), x=17, z=1479, ry=3))
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_8", 166, 360, d2=150), *BARK), x=34, z=1809, ry=4))
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_9", 148, 360, d2=132), *BARK), x=57, z=2138, ry=5))
        parts.append(s3d.at(s3d.material(s3d.sphere("coconut_10", 115), *COCONUT), x=176, z=2397))
        parts.append(s3d.at(s3d.material(s3d.sphere("coconut_11", 115), *COCONUT), x=41, y=77, z=2397))
        parts.append(s3d.at(s3d.material(s3d.sphere("coconut_12", 115), *COCONUT), x=41, y=-77, z=2397))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_13", 640, 190, 28), *LEAF), x=28, y=273, z=2527, ry=-20, rz=102))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_14", 520, 140, 24), *LEAF), x=-55, y=665, z=2427, ry=26, rz=102))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_15", 640, 190, 28), *LEAF), x=-179, y=86, z=2527, ry=-20, rz=162))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_16", 520, 140, 24), *LEAF), x=-560, y=210, z=2427, ry=26, rz=162))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_17", 640, 190, 28), *LEAF), x=-121, y=-187, z=2527, ry=-20, rz=222))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_18", 520, 140, 24), *LEAF), x=-419, y=-455, z=2427, ry=26, rz=222))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_19", 640, 190, 28), *LEAF), x=144, y=-273, z=2527, ry=-20, rz=282))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_20", 520, 140, 24), *LEAF), x=227, y=-665, z=2427, ry=26, rz=282))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_21", 640, 190, 28), *LEAF), x=352, y=-86, z=2527, ry=-20, rz=342))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_22", 520, 140, 24), *LEAF), x=733, y=-210, z=2427, ry=26, rz=342))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_23", 640, 190, 28), *LEAF), x=294, y=187, z=2527, ry=-20, rz=402))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_24", 520, 140, 24), *LEAF), x=591, y=455, z=2427, ry=26, rz=402))
    return s3d.assembly("palm_planter_fluted_marble", *parts)
