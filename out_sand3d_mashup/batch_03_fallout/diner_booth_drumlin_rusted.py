"""Weathered Drumlin Diner faded-burgundy booth with patched table (1460x1720x1060mm)."""
import sand3d as s3d

VINYL = ("leather", "#7A3434")
TOP = ("glossy_plastic", "#B8AE9A")
CHROME = ("chrome", "#D2D8DE")
DARK = ("steel", "#26282C")
LAMP = ("light", "#FFE296")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("bench_base_front", 1460, 480, 380), *DARK), y=-600, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("seat_cushion_front", 1436, 460, 110), *VINYL), y=-600, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("backrest_front", 1460, 120, 620), *VINYL), y=-790, z=440))
    parts.append(s3d.at(s3d.material(s3d.box("chrome_cap_front", 1472, 128, 32), *CHROME), y=-790, z=1048))
    parts.append(s3d.at(s3d.material(s3d.box("bench_base_rear", 1460, 480, 380), *DARK), y=600, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("seat_cushion_rear", 1436, 460, 110), *VINYL), y=600, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("backrest_rear", 1460, 120, 620), *VINYL), y=790, z=440))
    parts.append(s3d.at(s3d.material(s3d.box("chrome_cap_rear", 1472, 128, 32), *CHROME), y=790, z=1048))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("table_base", 420, 36), *CHROME), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("table_pedestal", 92, 704), *CHROME), z=36))
    parts.append(s3d.at(s3d.material(s3d.box("table_top", 1320, 720, 48), *TOP), z=740))
    parts.append(s3d.at(s3d.material(s3d.box("table_chrome_rim", 1332, 732, 32), *CHROME), z=748))
    return s3d.assembly("diner_booth_drumlin_rusted", *parts)
