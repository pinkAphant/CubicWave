"""Horizontal cross-flow roof-ridge wind turbine with 6-vane squirrel-cage rotor."""
import sand3d as s3d

STEEL = ("steel", "#45494E")
ALU = ("aluminium", "#AEB4BA")
DARK = ("painted_metal", "#23262A")


def build():
    parts = []
    # Gable-saddle mounting brackets cradling the rotor at z=0
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"saddle_bracket_{sx}", 48, 220, 120), *STEEL), x=sx * 451, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_{sx}", 32, 32, 260), *STEEL), x=sx * 451, z=110))
    # Central axle bar
    parts.append(s3d.at(s3d.material(s3d.box("axle_bar", 950, 36, 36), *STEEL), z=340))

    with s3d.facets(16):
        # 6-vane squirrel-cage rotor (780 mm wide)
        for i in range(6):
            parts.append(s3d.at(s3d.material(s3d.box(f"rotor_vane_{i}", 24, 140, 140), *ALU), x=-390 + i * 156, z=240))
        # End-cap generator housing
        parts.append(s3d.at(s3d.material(s3d.cylinder("gen_housing", 160, 120), *DARK), x=410, z=340, ry=90))

    return s3d.assembly("wind_solar_roof_gutter_turbine", *parts)
