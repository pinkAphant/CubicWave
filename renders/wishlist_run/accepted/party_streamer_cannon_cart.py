"""Wheeled stage confetti & streamer launcher rig with twin barrels and CO2 tank."""
import sand3d as s3d

STEEL = ("steel", "#1E2226")
ALU = ("aluminium", "#C8D0D8")
CO2 = ("painted_metal", "#2A9D8F")
BRASS = ("brass", "#D4AF37")


def build():
    parts = []
    with s3d.facets(8):
        for i, (wx, wy) in enumerate(((-180, -140), (180, -140), (-180, 140), (180, 140))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"caster_{i}", 60, 44), *STEEL), x=wx, y=wy, z=0))

    parts.append(s3d.at(s3d.material(s3d.box("base_plate", 480, 420, 24), *STEEL), z=44))
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_col", 120, 120, 220), *STEEL), z=68))

    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("co2_tank", 140, 420), *CO2), x=150, y=0, z=68))
        parts.append(s3d.at(s3d.material(s3d.cylinder("co2_valve", 36, 60), *BRASS), x=150, y=0, z=488))

    parts.append(s3d.at(s3d.material(s3d.box("yoke_head", 220, 160, 120), *STEEL), x=-40, z=288))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.tube("barrel_l", 96, 72, 420), *ALU), x=-110, y=-48, z=348, ry=90))
        parts.append(s3d.at(s3d.material(s3d.tube("barrel_r", 96, 72, 420), *ALU), x=-110, y=48, z=348, ry=90))

    return s3d.assembly("party_streamer_cannon_cart", *parts)
