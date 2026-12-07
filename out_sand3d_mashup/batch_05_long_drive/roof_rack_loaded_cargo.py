"""Rusted sedan roof rack loaded with a wooden supply crate and strapped spare wheel (1220x1180x440 mm)."""
import sand3d as s3d

RACK = ("steel", "#5A4132")
WOOD = ("pine", "#9C7A52")
TIRE = ("rubber", "#222426")
STRAP = ("fabric", "#C48E28")


def build():
    parts = []
    for sx in (-560, 560):
        for sy in (-440, 440):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 24, 24, 95), *RACK), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("rack_floor", 1180, 1140, 16), *RACK), z=92))
    for sy in (-560, 560):
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_y_{sy}", 1180, 18, 95), *RACK), y=sy, z=95))
    for sx in (-580, 580):
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_x_{sx}", 18, 1140, 95), *RACK), x=sx, z=95))
    # Wooden cargo crate on left half
    parts.append(s3d.at(s3d.material(s3d.box("crate", 460, 720, 320), *WOOD), x=-290, z=108))
    # Spare wheel lying on right half
    with s3d.facets(20):
        parts.append(s3d.at(s3d.material(s3d.tube("spare_tire", 560, 320, 180), *TIRE), x=250, z=108))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spare_rim", 328, 145), *RACK), x=250, z=124))
    # Tie-down straps over cargo
    parts.append(s3d.at(s3d.material(s3d.box("strap_crate", 480, 32, 12), *STRAP), x=-290, z=428))
    parts.append(s3d.at(s3d.material(s3d.box("strap_tire", 580, 32, 12), *STRAP), x=250, z=288))
    asm = s3d.assembly("roof_rack_loaded_cargo", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
