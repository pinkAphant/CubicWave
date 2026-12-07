"""Horizontal rusted cylindrical farm fuel tank on twin steel A-frame saddles with filler neck (1850x980x1480 mm)."""
import sand3d as s3d

TANK_WHT = ("painted_metal", "#C6BFB0")
RUST = ("steel", "#704228")
HOSE = ("rubber", "#222426")


def build():
    parts = []
    for sx in (-560, 560):
        parts.append(s3d.at(s3d.material(s3d.box(f"foot_{sx}", 80, 880, 36), *RUST), x=sx, z=0))
        for sy in (-340, 340):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 68, 68, 660), *RUST), x=sx, y=sy, z=36))
        parts.append(s3d.at(s3d.material(s3d.box(f"saddle_{sx}", 75, 760, 75), *RUST), x=sx, z=660))
    with s3d.facets(22):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_drum", 880, 1780), *TANK_WHT), x=-890, z=1080, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("fill_cap", 125, 110), *RUST), x=-240, z=1460))
        parts.append(s3d.at(s3d.material(s3d.cylinder("vent_pipe", 42, 160), *RUST), x=320, z=1460))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hose_drop", 34, 480), *HOSE), x=910, z=680))
    asm = s3d.assembly("fuel_tank_farm_saddle", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
