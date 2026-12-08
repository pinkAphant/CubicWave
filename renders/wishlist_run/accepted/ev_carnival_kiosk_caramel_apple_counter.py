"""Stylized low-poly carnival caramel apple counter kiosk (1900x1200x2350mm)."""
import sand3d as s3d

GREEN = ("painted_metal", "#2E8848")
COPPER = ("copper", "#C4723C")
CARAMEL = ("glossy_plastic", "#B86222")
APPLE_RED = ("glossy_plastic", "#C82828")
APPLE_GREEN = ("glossy_plastic", "#58A832")
STEEL = ("steel", "#B8C0C8")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Four corner posts (z=0..2080)
    with s3d.facets(8):
        for i, (px, py) in enumerate(((-880, -530), (880, -530), (-880, 530), (880, 530))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"kiosk_post_{i}", 72, 2080), *GREEN), x=px, y=py, z=0))

    # Front counter apron + countertop (z=880..960)
    parts.append(s3d.at(s3d.material(s3d.box("counter_apron", 1800, 60, 880), *GREEN), y=-530, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("counter_top", 1900, 1200, 80), *GREEN), z=880))

    # Copper caramel kettle on counter
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("caramel_kettle", 260, 220), *COPPER), x=-560, y=-120, z=960))
        parts.append(s3d.at(s3d.material(s3d.dome("kettle_lid", 260, 90), *COPPER), x=-560, y=-120, z=1180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("kettle_spout", 44, 140), *COPPER), x=-420, y=-120, z=1060, ry=55))

    # Crushed-nut topping trays
    for i, tx in enumerate((0, 220, 440)):
        parts.append(s3d.at(s3d.material(s3d.box(f"nut_tray_{i}", 180, 180, 60), *STEEL), x=tx, y=-120, z=960))
        parts.append(s3d.at(s3d.material(s3d.box(f"nut_fill_{i}", 150, 150, 30), *BRASS), x=tx, y=-120, z=1020))

    # Tiered apple rack on right counter
    parts.append(s3d.at(s3d.material(s3d.box("apple_rack_base", 420, 260, 40), *GREEN), x=620, y=-120, z=960))
    with s3d.facets(8):
        for i, (ax, ay, az, mat) in enumerate((
            (520, -180, 1000, APPLE_RED), (620, -180, 1000, APPLE_GREEN), (720, -180, 1000, APPLE_RED),
            (520, -60, 1000, APPLE_GREEN), (620, -60, 1000, APPLE_RED), (720, -60, 1000, APPLE_GREEN),
        )):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"counter_apple_{i}", 90), *mat), x=ax, y=ay, z=az))

    # Striped canopy roof (z=2080..2350)
    parts.append(s3d.at(s3d.material(s3d.box("canopy_roof", 1900, 1200, 270), *GREEN), z=2080))
    parts.append(s3d.at(s3d.material(s3d.box("canopy_valance_front", 1900, 30, 120), *BRASS), y=-600, z=2080))
    parts.append(s3d.at(s3d.material(s3d.box("canopy_valance_back", 1900, 30, 120), *BRASS), y=600, z=2080))

    return s3d.assembly("ev_carnival_kiosk_caramel_apple_counter", *parts)
