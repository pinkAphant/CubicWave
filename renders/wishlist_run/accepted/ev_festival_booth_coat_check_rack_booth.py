"""Double-tiered steel garment-rack coat-check booth with numbered tag counter and weather curtain."""
import sand3d as s3d

STEEL = ("steel", "#C4CCD4")
FABRIC = ("fabric", "#34383E")
SIGN = ("painted_metal", "#F4B400")
LIGHT = ("light", "#FFE45E")

W, D, H = 2200, 1300, 2200


def build():
    parts = []
    # Four corner steel posts (2200 x 1300 x 2200)
    for sx in (-1060, 1060):
        for sy in (-610, 610):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 80, 80, 2080), *STEEL), x=sx, y=sy, z=0))

    # Double-tiered steel garment-rack bars
    for tier, rz in enumerate((780, 1480)):
        parts.append(s3d.at(s3d.material(s3d.box(f"rack_bar_f_{tier}", 2040, 36, 36), *STEEL), y=-610, z=rz))
        parts.append(s3d.at(s3d.material(s3d.box(f"rack_bar_b_{tier}", 2040, 36, 36), *STEEL), y=610, z=rz))

    # Numbered tag counter at front
    parts.append(s3d.at(s3d.material(s3d.box("tag_counter", 2040, 320, 60), *STEEL), y=-490, z=960))
    parts.append(s3d.at(s3d.material(s3d.box("counter_apron", 2040, 40, 960), *FABRIC), y=-630, z=0))

    # Fabric weather curtain on rear
    parts.append(s3d.at(s3d.material(s3d.box("weather_curtain", 2040, 24, 1920), *FABRIC), y=610, z=120))

    # Top canopy roof + glowing sign
    parts.append(s3d.at(s3d.material(s3d.box("canopy_roof", 2200, 1300, 80), *FABRIC), z=2080))
    parts.append(s3d.at(s3d.material(s3d.box("booth_sign", 1200, 40, 180), *SIGN), y=-630, z=1880))
    parts.append(s3d.at(s3d.material(s3d.box("sign_light", 1100, 20, 100), *LIGHT), y=-640, z=1920))

    return s3d.assembly("ev_festival_booth_coat_check_rack_booth", *parts)
