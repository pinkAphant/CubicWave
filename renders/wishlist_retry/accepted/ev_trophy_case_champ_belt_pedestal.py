"""Stylized low-poly museum pedestal under a glass hood displaying a title belt."""
import sand3d as s3d

WALNUT = ("walnut", "#4E2C1A")
GLASS = ("glass", "#B8DCE8")
BRASS = ("brass", "#E8C038")
LEATHER = ("leather", "#1C1E22")
VELVET = ("velvet", "#6B1422")

WIDTH = 780
DEPTH = 680
HEIGHT = 1480


def build():
    parts = []
    # Walnut museum pedestal (z=0..860)
    plinth = s3d.at(s3d.material(s3d.box("pedestal_plinth", WIDTH, DEPTH, 80), *WALNUT), z=0)
    column = s3d.at(s3d.material(s3d.box("pedestal_column", 620, 520, 700), *WALNUT), z=80)
    cap = s3d.at(s3d.material(s3d.box("pedestal_cap", WIDTH, DEPTH, 80), *WALNUT), z=780)
    parts.extend([plinth, column, cap])

    # Velvet display cushion on top (z=860..920)
    cushion = s3d.at(s3d.material(s3d.box("velvet_cushion", 560, 420, 60), *VELVET), z=860)
    parts.append(cushion)

    # Leather title belt draped over cushion (z=920..1220)
    belt_strap = s3d.at(s3d.material(s3d.box("belt_leather_strap", 420, 48, 120), *LEATHER), z=920)
    belt_plate = s3d.at(s3d.material(s3d.box("belt_brass_plate", 260, 24, 180), *BRASS), y=-34, z=920)
    parts.extend([belt_strap, belt_plate])

    # Brass side posts supporting glass hood (z=860..1420)
    for sx in (-350, 350):
        for sy in (-290, 290):
            post = s3d.at(s3d.material(s3d.box(f"hood_post_{sx}_{sy}", 36, 36, 560), *BRASS), x=sx, y=sy, z=860)
            parts.append(post)

    # Glass hood (z=1420..1480)
    glass_hood = s3d.at(s3d.material(s3d.box("glass_hood", WIDTH, DEPTH, 60), *GLASS), z=1420)
    parts.append(glass_hood)

    return s3d.assembly("ev_trophy_case_champ_belt_pedestal", *parts)
