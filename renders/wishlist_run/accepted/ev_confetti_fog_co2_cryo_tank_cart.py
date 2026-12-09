"""Stylized low-poly confetti fog (co2 cryo tank cart) seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#3A4048")
ALU = ("aluminium", "#B8C0C8")
BRASS = ("brass", "#D8A84E")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    with s3d.facets(12):
        for sx in (-220, 220):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"wheel_{sx}", 220, 48), *RUBBER), x=sx, y=220, z=110, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("dolly_base", 520, 420, 40), *STEEL), z=110))
    parts.append(s3d.at(s3d.material(s3d.box("handle_l", 36, 36, 1200), *STEEL), x=-220, y=180, z=150))
    parts.append(s3d.at(s3d.material(s3d.box("handle_r", 36, 36, 1200), *STEEL), x=220, y=180, z=150))
    parts.append(s3d.at(s3d.material(s3d.box("handle_bar", 476, 36, 36), *STEEL), y=180, z=1314))
    with s3d.facets(12):
        for sx in (-120, 120):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"co2_tank_{sx}", 200, 1080), *ALU), x=sx, y=-40, z=150))
            parts.append(s3d.at(s3d.material(s3d.dome(f"tank_dome_{sx}", 200, 90), *ALU), x=sx, y=-40, z=1230))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"regulator_{sx}", 60, 80), *BRASS), x=sx, y=-40, z=1320))
    return s3d.assembly("ev_confetti_fog_co2_cryo_tank_cart", *parts)
