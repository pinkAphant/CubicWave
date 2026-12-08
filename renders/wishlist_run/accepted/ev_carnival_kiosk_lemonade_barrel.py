"""Stylized low-poly carnival lemonade barrel kiosk (1350x1350x2550 mm)."""
import sand3d as s3d

METAL = ("painted_metal", "#E8C820")
LEAF = ("painted_metal", "#2E7D32")
WOOD = ("oak", "#8D5A2B")
STEEL = ("steel", "#343A40")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("barrel_base", 1100, 1200), *METAL), z=0))
        parts.append(s3d.at(s3d.material(s3d.dome("lemon_dome", 1100, 420), *METAL), z=1200))
        parts.append(s3d.at(s3d.material(s3d.cylinder("leaf_crown", 320, 180), *LEAF), z=1620))
        parts.append(s3d.at(s3d.material(s3d.sphere("lemon_finial", 220), *METAL), z=1800))
    parts.append(s3d.at(s3d.material(s3d.box("serving_counter", 1200, 260, 60), *WOOD), y=-620, z=920))
    parts.append(s3d.at(s3d.material(s3d.box("juicer_press", 180, 180, 320), *STEEL), x=420, y=-420, z=980))
    return s3d.assembly("ev_carnival_kiosk_lemonade_barrel", *parts)
