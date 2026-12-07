"""Low hexagonal boardwalk timber-rimmed palm bed with coconuts (1500x1500x3200mm)."""
import sand3d as s3d

POT = ("oak", "#9B6B43")
TRIM = ("painted_metal", "#4F3B28")
SOIL = ("soil", "#4B382A")
BARK = ("bark", "#785A3F")
LEAF = ("leaf", "#2F8436")
COCONUT = ("bark", "#5B3A1E")


def build():
    parts = []
    with s3d.facets(6):
        parts.append(s3d.material(s3d.cylinder("hex_base_1", 1480, 440), *POT))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hex_cap_2", 1560, 80), *TRIM), z=440))
        parts.append(s3d.at(s3d.material(s3d.cylinder("soil_bed_3", 1320, 70), *SOIL), z=460))
    # Segmented palm trunk, coconuts, and radiating fronds
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_4", 220, 450, d2=204), *BARK), z=510, ry=-1))
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_5", 202, 450, d2=186), *BARK), x=-7, z=929, ry=-3))
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_6", 184, 450, d2=168), *BARK), x=-29, z=1349, ry=-4))
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_7", 166, 450, d2=150), *BARK), x=-58, z=1768, ry=-6))
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_8", 148, 450, d2=132), *BARK), x=-102, z=2186, ry=-8))
        parts.append(s3d.at(s3d.material(s3d.sphere("coconut_9", 115), *COCONUT), x=-70, z=2531))
        parts.append(s3d.at(s3d.material(s3d.sphere("coconut_10", 115), *COCONUT), x=-205, y=77, z=2531))
        parts.append(s3d.at(s3d.material(s3d.sphere("coconut_11", 115), *COCONUT), x=-205, y=-77, z=2531))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_12", 640, 190, 28), *LEAF), x=-136, y=278, z=2661, ry=-20, rz=85))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_13", 520, 140, 24), *LEAF), x=-101, y=677, z=2561, ry=26, rz=85))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_14", 640, 190, 28), *LEAF), x=-362, y=194, z=2661, ry=-20, rz=136))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_15", 520, 140, 24), *LEAF), x=-650, y=472, z=2561, ry=26, rz=136))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_16", 640, 190, 28), *LEAF), x=-438, y=-34, z=2661, ry=-20, rz=187))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_17", 520, 140, 24), *LEAF), x=-835, y=-82, z=2561, ry=26, rz=187))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_18", 640, 190, 28), *LEAF), x=-305, y=-240, z=2661, ry=-20, rz=239))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_19", 520, 140, 24), *LEAF), x=-511, y=-582, z=2561, ry=26, rz=239))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_20", 640, 190, 28), *LEAF), x=-65, y=-263, z=2661, ry=-20, rz=290))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_21", 520, 140, 24), *LEAF), x=71, y=-638, z=2561, ry=26, rz=290))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_22", 640, 190, 28), *LEAF), x=105, y=-86, z=2661, ry=-20, rz=342))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_23", 520, 140, 24), *LEAF), x=485, y=-210, z=2561, ry=26, rz=342))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_24", 640, 190, 28), *LEAF), x=73, y=152, z=2661, ry=-20, rz=393))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_25", 520, 140, 24), *LEAF), x=409, y=370, z=2561, ry=26, rz=393))
    return s3d.assembly("palm_planter_hex_boardwalk", *parts)
