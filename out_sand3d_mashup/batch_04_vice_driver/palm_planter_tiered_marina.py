"""Tiered marina stone fountain-planter with tall coconut palm (1600x1600x3900mm)."""
import sand3d as s3d

POT = ("concrete", "#CFC7B8")
TRIM = ("painted_metal", "#3CAEA3")
SOIL = ("soil", "#4B382A")
BARK = ("bark", "#6B4E35")
LEAF = ("leaf", "#2A7B3F")
COCONUT = ("bark", "#5B3A1E")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("tier1_1", 1600, 320), *POT))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tier2_2", 1240, 360), *POT), z=320))
        parts.append(s3d.at(s3d.material(s3d.cylinder("trim_ring_3", 1300, 80), *TRIM), z=640))
        parts.append(s3d.at(s3d.material(s3d.cylinder("soil_bed_4", 1080, 70), *SOIL), z=660))
    # Segmented palm trunk, coconuts, and radiating fronds
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_5", 220, 540, d2=204), *BARK), z=710, ry=1))
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_6", 202, 540, d2=186), *BARK), x=8, z=1219, ry=2))
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_7", 184, 540, d2=168), *BARK), x=26, z=1729, ry=3))
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_8", 166, 540, d2=150), *BARK), x=53, z=2238, ry=4))
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_seg_9", 148, 540, d2=132), *BARK), x=88, z=2747, ry=6))
        parts.append(s3d.at(s3d.material(s3d.sphere("coconut_10", 115), *COCONUT), x=232, z=3184))
        parts.append(s3d.at(s3d.material(s3d.sphere("coconut_11", 115), *COCONUT), x=97, y=77, z=3184))
        parts.append(s3d.at(s3d.material(s3d.sphere("coconut_12", 115), *COCONUT), x=97, y=-77, z=3184))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_13", 640, 190, 28), *LEAF), x=247, y=259, z=3314, ry=-20, rz=68))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_14", 520, 140, 24), *LEAF), x=397, y=630, z=3214, ry=26, rz=68))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_15", 640, 190, 28), *LEAF), x=32, y=257, z=3314, ry=-20, rz=113))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_16", 520, 140, 24), *LEAF), x=-123, y=625, z=3214, ry=26, rz=113))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_17", 640, 190, 28), *LEAF), x=-117, y=104, z=3314, ry=-20, rz=158))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_18", 520, 140, 24), *LEAF), x=-488, y=254, z=3214, ry=26, rz=158))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_19", 640, 190, 28), *LEAF), x=-115, y=-109, z=3314, ry=-20, rz=203))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_20", 520, 140, 24), *LEAF), x=-483, y=-265, z=3214, ry=26, rz=203))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_21", 640, 190, 28), *LEAF), x=37, y=-259, z=3314, ry=-20, rz=248))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_22", 520, 140, 24), *LEAF), x=-112, y=-630, z=3214, ry=26, rz=248))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_23", 640, 190, 28), *LEAF), x=251, y=-257, z=3314, ry=-20, rz=293))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_24", 520, 140, 24), *LEAF), x=407, y=-625, z=3214, ry=26, rz=293))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_25", 640, 190, 28), *LEAF), x=401, y=-104, z=3314, ry=-20, rz=338))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_26", 520, 140, 24), *LEAF), x=772, y=-254, z=3214, ry=26, rz=338))
    parts.append(s3d.at(s3d.material(s3d.box("frond_in_27", 640, 190, 28), *LEAF), x=400, y=109, z=3314, ry=-20, rz=383))
    parts.append(s3d.at(s3d.material(s3d.box("frond_out_28", 520, 140, 24), *LEAF), x=768, y=265, z=3214, ry=26, rz=383))
    return s3d.assembly("palm_planter_tiered_marina", *parts)
