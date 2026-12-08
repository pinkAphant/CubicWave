"""wind_solar_shrouded_duct_turbine — 1100x1150x2450 mm ducted-shroud wasteland wind turbine.

Flanged `steel` (#5c4030) pipe mast topped by a flared `painted_metal` (#385a78)
Venturi cowling shroud enclosing a 5-blade `aluminium` (#a8aeb4) rotor and rear tail fin.
"""
import math
import sand3d as s3d

STEEL = ("steel", "#5C4030")
SHROUD = ("painted_metal", "#385A78")
ALU = ("aluminium", "#A8AEB4")

H = 2450


def build():
    parts = []
    # flanged pipe mast
    with s3d.facets(18):
        parts.append(s3d.material(s3d.cylinder("base_flange", 420, 40), *STEEL))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast_pipe", 140, 1960), *STEEL), z=40))
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_flange", 300, 40), *STEEL), z=2000))
        parts.append(s3d.at(s3d.material(s3d.cylinder("nacelle", 220, 320), *SHROUD), z=2120, ry=90))

    # Venturi cowling shroud: flared ring around the rotor plane
    with s3d.facets(18):
        prof = s3d.poly([(560, 0), (520, 0), (430, 260), (470, 260)])
        shroud = s3d.material(s3d.revolve("venturi_shroud", prof), *SHROUD)
        parts.append(s3d.at(shroud, z=2180, rx=90))

    # 5-blade rotor on the mast front
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("rotor_hub", 160, 120), *ALU),
                            y=-160, z=2180, rx=90))
    for i in range(5):
        ang = i * 72
        blade = s3d.material(s3d.box(f"blade_{i}", 90, 20, 420), *ALU)
        parts.append(s3d.at(blade, y=-220, z=2180, ry=ang))

    # rear tail fin
    fin = s3d.material(s3d.box("tail_fin", 20, 300, 380), *SHROUD)
    parts.append(s3d.at(fin, y=425, z=2060))

    return s3d.assembly("wind_solar_shrouded_duct_turbine", *parts)
