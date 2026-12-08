"""Red steel solvent parts-washer sink tub with propped lid and gooseneck."""
import sand3d as s3d

STEEL = ("steel", "#45494E")
RED = ("painted_metal", "#B32B24")
BRUSHED = ("brushed_steel", "#969CA2")
BLACK = ("rubber", "#222428")


def build():
    parts = []
    with s3d.facets(12):
        for sx in (-390, 390):
            for sy in (-240, 240):
                parts.append(s3d.at(s3d.material(s3d.box(f"stand_leg_{sx}_{sy}", 40, 40, 720), *STEEL), x=sx, y=sy, z=0))
        parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 820, 520, 24), *STEEL), z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pump_drum", 220, 220), *BLACK), x=-220, y=0, z=244))

    tub_outer = s3d.at(s3d.material(s3d.box("washer_tub", 880, 580, 200), *RED), z=720)
    tub_cav = s3d.at(s3d.box("washer_tub_cavity", 820, 520, 180), z=740)
    parts.append(s3d.cut(tub_outer, tub_cav))

    parts.append(s3d.at(s3d.material(s3d.box("fusible_lid", 860, 560, 20), *RED), y=260, z=880, rx=-68))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("gooseneck_pipe", 32, 260), *BRUSHED), x=280, y=120, z=740))
        parts.append(s3d.at(s3d.material(s3d.cylinder("gooseneck_spout", 24, 140), *BRUSHED), x=280, y=120, z=980, rx=75))

    return s3d.assembly("welding_parts_washer_tub", *parts)
