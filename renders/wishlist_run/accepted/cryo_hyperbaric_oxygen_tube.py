"""Clinical hyperbaric oxygen pressure chamber with rolling stretcher."""
import sand3d as s3d

WIDTH = 960
DEPTH = 2100
HEIGHT = 1220

STEEL = ("painted_metal", "#E4E0D6")
GLASS = ("glass", "#D8EEF4")
BRASS = ("brass", "#C49A42")
DARK = ("painted_metal", "#2A2E34")


def build():
    parts = []
    # Steel cradle legs seated at z=0
    for sx in (-320, 320):
        for sy in (-620, 620):
            parts.append(s3d.at(s3d.material(s3d.box(f"cradle_leg_{sx}_{sy}", 64, 64, 420), *DARK), x=sx, y=sy, z=0))
    # Horizontal acrylic cylinder (820 mm dia, 1220 mm long)
    with s3d.facets(20):
        tube = s3d.at(s3d.material(s3d.cylinder("chamber_tube", 820, 1220), *GLASS), y=610, z=810, rx=90)
        parts.append(tube)
        # Bolted brass end bulkheads
        for sy, tag in ((-610, "front"), (610, "rear")):
            bulk = s3d.at(s3d.material(s3d.cylinder(f"bulkhead_{tag}", 860, 48), *BRASS), y=sy, z=810, rx=90)
            parts.append(bulk)
        # Rolling patient stretcher protruding from front
        stretcher = s3d.at(s3d.material(s3d.box("patient_stretcher", 620, 680, 60), *STEEL), y=-950, z=420)
        parts.append(stretcher)
    return s3d.assembly("cryo_hyperbaric_oxygen_tube", *parts)
