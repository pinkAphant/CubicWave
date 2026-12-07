"""Floor-standing industrial drill press crafting station with adjustable table 880x820x1860 mm."""
import sand3d as s3d

BODY = ("painted_metal", "#3E5466")
STEEL = ("steel", "#363B40")
CHROME = ("chrome", "#B8C0C8")
LED = ("light", "#FFE066")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_foot", 680, 760, 110), *STEEL), z=0))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("column", 140, 1540), *CHROME), y=180, z=110))
        parts.append(s3d.at(s3d.material(s3d.cylinder("work_table", 520, 56), *STEEL), y=-40, z=980))
        parts.append(s3d.at(s3d.material(s3d.cylinder("chuck", 90, 200), *CHROME), y=-100, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("head_housing", 380, 680, 340), *BODY), y=-20, z=1520))
    parts.append(s3d.at(s3d.material(s3d.box("work_led", 120, 40, 40), *LED), y=-240, z=1480))
    return s3d.assembly("wb_drill_press_station", *parts)
