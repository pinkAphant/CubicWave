"""Pedestal chrome champagne cooler with ice and two bottles."""
import sand3d as s3d

CHROME = ("chrome", "#dce2e8")
ICE = ("snow", "#eaf6fa")
BOTTLE = ("glass", "#15803d")
GOLD = ("brass", "#d8a84e")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("weighted_floor_pedestal", 320, 40), *CHROME))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_stem", 60, 220), *CHROME), z=40))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cooler_collar", 220, 20), *CHROME), z=260))
        parts.append(s3d.at(s3d.material(s3d.tube("ring_handle_ice_bucket", 220, 180, 220), *CHROME), z=280))
        parts.append(s3d.at(s3d.material(s3d.cylinder("packed_ice", 170, 150), *ICE), z=300))
        for i, x in enumerate((-45, 45)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"champagne_bottle_{i}", 76, 320), *BOTTLE), x=x, z=350))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"gold_bottle_neck_{i}", 30, 90), *GOLD), x=x, z=670))
    return s3d.assembly("xmas_new_year_champagne_cooler", *parts)
