"""Patched brown-leather wasteland canteen dining booth (1440x1700x1040mm)."""
import sand3d as s3d

VINYL = ("leather", "#6E4A32")
TOP = ("glossy_plastic", "#9A8E78")
CHROME = ("chrome", "#D2D8DE")
DARK = ("steel", "#26282C")
LAMP = ("light", "#FFE296")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("bench_base_front", 1440, 480, 380), *DARK), y=-590, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("seat_cushion_front", 1416, 460, 110), *VINYL), y=-590, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("backrest_front", 1440, 120, 620), *VINYL), y=-780, z=440))
    parts.append(s3d.at(s3d.material(s3d.box("chrome_cap_front", 1452, 128, 32), *CHROME), y=-780, z=1048))
    parts.append(s3d.at(s3d.material(s3d.box("bench_base_rear", 1440, 480, 380), *DARK), y=590, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("seat_cushion_rear", 1416, 460, 110), *VINYL), y=590, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("backrest_rear", 1440, 120, 620), *VINYL), y=780, z=440))
    parts.append(s3d.at(s3d.material(s3d.box("chrome_cap_rear", 1452, 128, 32), *CHROME), y=780, z=1048))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("table_base", 420, 36), *CHROME), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("table_pedestal", 92, 704), *CHROME), z=36))
    parts.append(s3d.at(s3d.material(s3d.box("table_top", 1300, 720, 48), *TOP), z=740))
    parts.append(s3d.at(s3d.material(s3d.box("table_chrome_rim", 1312, 732, 32), *CHROME), z=748))
    return s3d.assembly("diner_booth_canteen_leather", *parts)
