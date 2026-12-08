"""Wheeled race-engineer pit-wall timing stand with dual telemetry screens."""
import sand3d as s3d

ALU = ("aluminium", "#282C30")
FABRIC = ("fabric", "#2E5896")
SCREEN = ("light", "#48E8FF")
RUBBER = ("rubber", "#1E2024")

W, D, H = 1640, 860, 2140


def build():
    parts = []
    with s3d.facets(10):
        for sx in (-1, 1):
            for sy in (-1, 1):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"caster_{sx}_{sy}", 110, 44), *RUBBER), x=sx * 720, y=sy * 320, z=0))
                parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 44, 44, 1820), *ALU), x=sx * 720, y=sy * 320, z=44))

    parts.append(s3d.at(s3d.material(s3d.box("desk_top", W, D, 44), *ALU), z=820))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", W - 80, D - 80, 28), *ALU), z=320))
    parts.append(s3d.at(s3d.material(s3d.box("back_panel", W - 80, 28, 1180), *ALU), y=320, z=864))
    parts.append(s3d.at(s3d.material(s3d.box("sun_roof", W, D, 44), *FABRIC), z=H - 44))

    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"telemetry_screen_{sx}", 560, 36, 360), *SCREEN), x=sx * 360, y=280, z=980))

    return s3d.assembly("pit_lane_timing_stand_cart", *parts)
