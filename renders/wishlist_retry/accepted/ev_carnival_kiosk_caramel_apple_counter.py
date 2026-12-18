"""Stylized low-poly 1900x1200x2350 mm carnival caramel apple counter at z=0."""
import sand3d as s3d

GREEN = ("painted_metal", "#2E8848")
COPPER = ("copper", "#C4723C")
RED = ("painted_metal", "#C82824")
CREAM = ("painted_metal", "#F2E8D0")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    s3d.facets(8)
    parts = []
    # Four corner posts (1900 x 1200 overall)
    for sx in (-880, 880):
        for sy in (-530, 530):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 60, 60, 2100), *GREEN), x=sx, y=sy, z=0))
    # Front counter body + top
    parts.append(s3d.at(s3d.material(s3d.box("counter_body", 1700, 420, 880), *GREEN), y=-390, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("counter_top", 1760, 480, 40), *CREAM), y=-390, z=880))
    # Back shelf
    parts.append(s3d.at(s3d.material(s3d.box("back_shelf", 1700, 300, 40), *CREAM), y=380, z=900))
    # Copper caramel kettle on the counter
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("caramel_kettle", 320, 300), *COPPER), x=-520, y=-390, z=920))
        parts.append(s3d.at(s3d.material(s3d.dome("kettle_lid", 320, 120), *COPPER), x=-520, y=-390, z=1220))
    # Crushed-nut topping trays
    for i, tx in enumerate((0, 300, 600)):
        parts.append(s3d.at(s3d.material(s3d.box(f"nut_tray_{i}", 240, 240, 60), *STEEL), x=tx, y=-390, z=920))
    # Tiered apple rack on the back shelf
    parts.append(s3d.at(s3d.material(s3d.box("apple_rack", 700, 260, 40), *CREAM), x=-300, y=380, z=940))
    with s3d.facets(6):
        for i in range(4):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"apple_{i}", 110), *RED), x=-540 + i * 160, y=380, z=980))
    # Striped canopy roof to z=2350
    parts.append(s3d.at(s3d.material(s3d.box("canopy_fascia", 1900, 1200, 160), *GREEN), z=2100))
    parts.append(s3d.at(s3d.material(s3d.wedge("canopy_roof", 1900, 1200, 90), *CREAM), z=2260))
    return s3d.assembly("ev_carnival_kiosk_caramel_apple_counter", *parts)
