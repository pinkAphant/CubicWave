"""High pole-mounted solar panel with concrete footing and junction box 1540x1020x2240 mm."""
import sand3d as s3d

BASE = ("concrete", "#7A7D80")
STEEL = ("steel", "#42484E")
FRAME = ("aluminium", "#A8B0B8")
CELL = ("glass", "#1B3358")
BOX = ("painted_metal", "#8C422B")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("footing", 760, 760, 220), *BASE), z=0))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pole", 160, 1580), *STEEL), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("jbox", 260, 180, 320), *BOX), x=180, z=1020))
    parts.append(s3d.at(s3d.material(s3d.box("panel_frame", 1540, 1020, 64), *FRAME), z=1820, rx=-28))
    parts.append(s3d.at(s3d.material(s3d.box("panel_cells", 1450, 930, 20), *CELL), z=1876, rx=-28))
    return s3d.assembly("solar_pole_mounted", *parts)
