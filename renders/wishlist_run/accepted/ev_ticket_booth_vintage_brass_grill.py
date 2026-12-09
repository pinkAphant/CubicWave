"""Stylized low-poly vintage brass-grill ticket booth (1350x1350x2600mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#5C3A22")
BRASS = ("brass", "#D4A83A")
COPPER = ("copper", "#B86B3A")
GLASS = ("glass", "#D8EEF2")
STEEL = ("steel", "#343A40")


def build():
    parts = []
    # Base plinth
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 1350, 1350, 120), *STEEL), z=0))
    # Four corner walnut posts
    for sx in (-625, 625):
        for sy in (-625, 625):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 90, 90, 2080), *WALNUT), x=sx, y=sy, z=120))
    # Lower walnut skirt panels
    parts.append(s3d.at(s3d.material(s3d.box("skirt_front", 1160, 40, 880), *WALNUT), y=-625, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("skirt_back", 1160, 40, 880), *WALNUT), y=625, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("skirt_left", 40, 1160, 880), *WALNUT), x=-625, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("skirt_right", 40, 1160, 880), *WALNUT), x=625, z=120))
    # Brass teller counter ledge
    parts.append(s3d.at(s3d.material(s3d.box("teller_ledge", 1320, 220, 48), *BRASS), y=-660, z=1000))
    # Ornate brass vertical teller bars on front
    for bx in (-420, -210, 0, 210, 420):
        parts.append(s3d.at(s3d.material(s3d.box(f"teller_bar_{bx}", 24, 24, 420), *BRASS), x=bx, y=-625, z=1220))
    # Upper glass transom band
    parts.append(s3d.at(s3d.material(s3d.box("transom_front", 1160, 16, 320), *GLASS), y=-625, z=1880))
    parts.append(s3d.at(s3d.material(s3d.box("transom_back", 1160, 16, 320), *GLASS), y=625, z=1880))
    parts.append(s3d.at(s3d.material(s3d.box("transom_left", 16, 1160, 320), *GLASS), x=-625, z=1880))
    parts.append(s3d.at(s3d.material(s3d.box("transom_right", 16, 1160, 320), *GLASS), x=625, z=1880))
    # Roof cornice + domed copper cupola
    parts.append(s3d.at(s3d.material(s3d.box("roof_cornice", 1350, 1350, 90), *WALNUT), z=2200))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.dome("copper_cupola", 720, 220), *COPPER), z=2290))
        parts.append(s3d.at(s3d.material(s3d.cone("cupola_finial", 80, 90, d2=16), *BRASS), z=2510))
    return s3d.assembly("ev_ticket_booth_vintage_brass_grill", *parts)
