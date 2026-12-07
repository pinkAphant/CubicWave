"""Vault-Tec blue-vinyl subterranean mess-hall booth (1520x1800x1080mm)."""
import sand3d as s3d

VINYL = ("leather", "#2D5482")
TOP = ("glossy_plastic", "#D8D4C2")
CHROME = ("chrome", "#D2D8DE")
DARK = ("steel", "#26282C")
LAMP = ("light", "#FFE296")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("bench_base_front", 1520, 480, 380), *DARK), y=-640, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("seat_cushion_front", 1496, 460, 110), *VINYL), y=-640, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("backrest_front", 1520, 120, 620), *VINYL), y=-830, z=440))
    parts.append(s3d.at(s3d.material(s3d.box("chrome_cap_front", 1532, 128, 32), *CHROME), y=-830, z=1048))
    parts.append(s3d.at(s3d.material(s3d.box("bench_base_rear", 1520, 480, 380), *DARK), y=640, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("seat_cushion_rear", 1496, 460, 110), *VINYL), y=640, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("backrest_rear", 1520, 120, 620), *VINYL), y=830, z=440))
    parts.append(s3d.at(s3d.material(s3d.box("chrome_cap_rear", 1532, 128, 32), *CHROME), y=830, z=1048))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("table_base", 420, 36), *CHROME), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("table_pedestal", 92, 704), *CHROME), z=36))
    parts.append(s3d.at(s3d.material(s3d.box("table_top", 1380, 720, 48), *TOP), z=740))
    parts.append(s3d.at(s3d.material(s3d.box("table_chrome_rim", 1392, 732, 32), *CHROME), z=748))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("lamp_stem", 24, 340), *CHROME), z=788))
        parts.append(s3d.at(s3d.material(s3d.cone("lamp_shade", 210, 130, d2=90), *LAMP), z=1110))
    return s3d.assembly("diner_booth_vault_mess", *parts)
