"""Stylized low-poly museum pedestal under a glass hood displaying a title belt."""
import sand3d as s3d

WALNUT = ("walnut", "#4E2C1A")
GLASS = ("glass", "#B8DCE8")
BRASS = ("brass", "#E8C038")
LEATHER = ("leather", "#1C1E22")
VELVET = ("velvet", "#6B1C2A")

WIDTH = 780
DEPTH = 680
HEIGHT = 1480


def build():
    parts = []
    # Velvet-draped walnut museum pedestal (z=0..680)
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_base", WIDTH, DEPTH, 80), *WALNUT), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_column", 620, 520, 520), *WALNUT), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_crown", WIDTH, DEPTH, 80), *WALNUT), z=600))
    parts.append(s3d.at(s3d.material(s3d.box("velvet_drape", 660, 560, 24), *VELVET), z=680))

    # Glass hood (z=704..1480)
    for i, (gx, gy) in enumerate(((-360, -310), (360, -310), (-360, 310), (360, 310))):
        parts.append(s3d.at(s3d.material(s3d.box(f"hood_post_{i}", 24, 24, 776), *WALNUT), x=gx, y=gy, z=704))
    parts.append(s3d.at(s3d.material(s3d.box("glass_front", 700, 12, 756), *GLASS), y=-310, z=704))
    parts.append(s3d.at(s3d.material(s3d.box("glass_back", 700, 12, 756), *GLASS), y=310, z=704))
    parts.append(s3d.at(s3d.material(s3d.box("glass_left", 12, 600, 756), *GLASS), x=-360, z=704))
    parts.append(s3d.at(s3d.material(s3d.box("glass_right", 12, 600, 756), *GLASS), x=360, z=704))
    parts.append(s3d.at(s3d.material(s3d.box("glass_roof", WIDTH, DEPTH, 24), *GLASS), z=1456))

    # Leather title belt standing upright on velvet drape
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("belt_strap", 220, 48), *LEATHER), y=24, z=920, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("belt_championship_medallion", 260, 44), *BRASS), y=-20, z=920, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("belt_center_inlay", 140, 16), *LEATHER), y=-60, z=920, rx=90))
        for i, sx in enumerate((-1, 1)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"side_plate_{i}", 110, 24), *BRASS), x=sx * 160, y=-12, z=920, rx=90))

    return s3d.assembly("ev_trophy_case_champ_belt_pedestal", *parts)
