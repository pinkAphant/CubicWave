"""Horizontal cross-flow roof-ridge wind turbine with 6-vane squirrel-cage rotor."""
import sand3d as s3d

STEEL = ("steel", "#45494E")
ALU = ("aluminium", "#AEB4BA")
COPPER = ("copper", "#B87333")


def build():
    parts = []
    # Gable-saddle mounting brackets at z=0
    for sx in (-320, 320):
        parts.append(s3d.at(s3d.material(s3d.box(f"saddle_{sx}", 110, 420, 24), *STEEL), x=sx, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_f_{sx}", 36, 36, 220), *STEEL), x=sx, y=-120, z=24))
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_b_{sx}", 36, 36, 220), *STEEL), x=sx, y=120, z=24))

    # Central generator housing along X (780 mm wide)
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("generator_housing", 180, 520), *ALU), x=-260, z=340, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("end_cap_l", 200, 40), *STEEL), x=-300, z=340, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("end_cap_r", 200, 40), *STEEL), x=260, z=340, ry=90))

    # 6-vane squirrel-cage rotor blades (radial vanes along X)
    for i in range(6):
        parts.append(s3d.at(s3d.material(s3d.box(f"rotor_vane_{i}", 480, 14, 140), *ALU), x=0, z=340, rx=i * 60))

    return s3d.assembly("wind_solar_roof_gutter_turbine", *parts)
