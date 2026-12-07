"""Heavy H-frame hydraulic crafting press with overhead cylinder and pressure gauge 1240x840x1960 mm."""
import sand3d as s3d

FRAME = ("painted_metal", "#B63A2C")
STEEL = ("steel", "#363B40")
RAM = ("chrome", "#BCC4CC")
GAUGE = ("brass", "#C69E42")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("foot_l", 160, 840, 100), *FRAME), x=-520, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("foot_r", 160, 840, 100), *FRAME), x=520, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("col_l", 140, 180, 1860), *FRAME), x=-520, z=100))
    parts.append(s3d.at(s3d.material(s3d.box("col_r", 140, 180, 1860), *FRAME), x=520, z=100))
    parts.append(s3d.at(s3d.material(s3d.box("bed_beam", 1180, 260, 140), *STEEL), z=820))
    parts.append(s3d.at(s3d.material(s3d.box("top_beam", 1240, 260, 180), *FRAME), z=1780))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("ram_cyl", 180, 560), *RAM), z=1220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("gauge_dial", 120, 44), *GAUGE), x=280, y=-140, z=1820, rx=90))
    return s3d.assembly("wb_hydraulic_press", *parts)
