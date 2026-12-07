"""Twin-wide resort cabana pool daybed with shade canopy frame (1640x2060x2120mm)."""
import sand3d as s3d

FRAME = ("aluminium", "#F4F6F8")
PAD = ("fabric", "#48C4C8")
ACC = ("painted_metal", "#9C6644")
RUBBER = ("rubber", "#22262C")


def build():
    parts = []
    # Twin-wide resort pool cabana daybed with four-poster canopy
    parts.append(s3d.at(s3d.material(s3d.box("post_1", 90, 90, 2100), *ACC), x=-740, y=-940))
    parts.append(s3d.at(s3d.material(s3d.box("post_2", 90, 90, 2100), *ACC), x=-740, y=940))
    parts.append(s3d.at(s3d.material(s3d.box("post_3", 90, 90, 2100), *ACC), x=740, y=-940))
    parts.append(s3d.at(s3d.material(s3d.box("post_4", 90, 90, 2100), *ACC), x=740, y=940))
    parts.append(s3d.at(s3d.material(s3d.box("bed_frame_5", 1620, 2020, 220), *ACC), z=160))
    parts.append(s3d.at(s3d.material(s3d.box("mattress_6", 1520, 1920, 180), *FRAME), z=380))
    parts.append(s3d.at(s3d.material(s3d.box("pillow_7", 620, 260, 140), *PAD), x=-380, y=720, z=560, rx=-20))
    parts.append(s3d.at(s3d.material(s3d.box("pillow_8", 620, 260, 140), *PAD), x=380, y=720, z=560, rx=-20))
    parts.append(s3d.at(s3d.material(s3d.box("canopy_top_9", 1660, 2060, 60), *PAD), z=2060))
    return s3d.assembly("pool_lounger_cabana_daybed", *parts)
