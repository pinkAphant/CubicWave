"""Alchemist Water-Bath Heater 740x480x560 mm seated at z=0."""
import sand3d as s3d

COPPER = ("copper", "#C46E38")
STEEL = ("steel", "#2C3038")
GLASS = ("glass", "#D8F2F8")
WATER = ("water", "#48A8C8")
THERM = ("plastic", "#E8E4D8")


def build():
    parts = []
    # Four steel legs at z=0..220
    with s3d.facets(8):
        for lx in (-320, 320):
            for ly in (-190, 190):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"leg_{lx}_{ly}", 36, 220), *STEEL), x=lx, y=ly, z=0))

    # Copper heated water trough (hollowed) at z=220..420
    trough_outer = s3d.at(s3d.box("copper_trough", 740, 480, 200), z=220)
    trough_cut = s3d.at(s3d.box("trough_cavity", 680, 420, 170), z=250)
    trough = s3d.cut(trough_outer, trough_cut)
    parts.append(s3d.material(trough, *COPPER))

    # Water bath inside trough
    parts.append(s3d.at(s3d.material(s3d.box("bath_water", 670, 410, 120), *WATER), z=250))

    # Three submerged glass Erlenmeyer flasks + thermometer stem
    with s3d.facets(10):
        for fx in (-200, 0, 200):
            parts.append(s3d.at(s3d.material(s3d.cone(f"flask_{fx}", 110, 180, d2=36), *GLASS), x=fx, y=0, z=260))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"flask_neck_{fx}", 36, 100), *GLASS), x=fx, y=0, z=440))
        parts.append(s3d.at(s3d.material(s3d.cylinder("thermometer_stem", 18, 320), *THERM), x=300, y=120, z=260))

    return s3d.assembly("alchemy_bain_marie_bath", *parts)
