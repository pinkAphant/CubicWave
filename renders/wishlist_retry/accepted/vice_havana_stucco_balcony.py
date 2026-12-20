"""Sunflower and turquoise Art Deco stucco balcony (2000x750x1050mm)."""
import sand3d as s3d

SUNFLOWER = ("concrete", "#E8B838")
TURQUOISE = ("painted_metal", "#2AB7CA")
CHROME = ("chrome", "#D8E0E6")
LIGHT = ("light", "#FFE45E")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("balcony_stucco_slab", 2000, 750, 180), *SUNFLOWER), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("turquoise_fascia", 2000, 40, 140), *TURQUOISE), y=-375, z=20))
    with s3d.facets(8):
        for i, px in enumerate((-960, -480, 0, 480, 960)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"fluted_pilaster_{i}", 54, 820), *TURQUOISE), x=px, y=-340, z=180))
        parts.append(s3d.at(s3d.material(s3d.box("chrome_top_rail", 2000, 44, 44), *CHROME), y=-340, z=980))
        parts.append(s3d.at(s3d.material(s3d.box("balcony_light_bar", 1600, 24, 24), *LIGHT), y=-360, z=920))
    return s3d.assembly("vice_havana_stucco_balcony", *parts)
