"""Portable 3x2 solar shade canopy on telescoping aluminium legs (2100x1650x2150 mm)."""
import sand3d as s3d

ALU = ("aluminium", "#a2a8ae")
CELL = ("glass", "#1e324a")
FRAME = ("painted_metal", "#385a70")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-960, 960):
            for sy in (-735, 735):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"leg_{sx}_{sy}", 60, 1900), *ALU), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("canopy_frame", 2100, 1650, 60), *FRAME), z=1900))
    for i in range(3):
        for j in range(2):
            parts.append(s3d.at(s3d.material(s3d.box(f"module_{i}_{j}", 640, 760, 40), *CELL),
                                x=-680 + i * 680, y=-400 + j * 800, z=1960, rx=12))
    parts.append(s3d.at(s3d.material(s3d.box("junction_box", 300, 200, 120), *FRAME), z=1780))
    return s3d.assembly("wind_solar_portable_canopy", *parts)
