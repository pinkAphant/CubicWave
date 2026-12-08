"""Brushed-aluminium planted-tank CO2 pressurized cylinder with dual-gauge regulator."""
import sand3d as s3d

ALU = ("aluminium", "#C8D0D8")
BRASS = ("brass", "#D9AC3C")
DARK = ("plastic", "#23262C")
GLASS = ("glass", "#D8EEF2")
WATER = ("water", "#88C8E8")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("rubber_foot", 124, 16), *DARK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("co2_tank", 120, 320), *ALU), z=16))
        parts.append(s3d.at(s3d.material(s3d.cone("tank_shoulder", 120, 48, d2=44), *ALU), z=336))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_valve", 36, 44), *BRASS), z=384))
        parts.append(s3d.at(s3d.material(s3d.cylinder("regulator_body", 56, 48), *BRASS), x=42, z=396, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("dial_low", 44, 18), *DARK), x=82, z=416, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("dial_high", 44, 18), *DARK), x=82, z=416, y=48, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bubble_counter", 32, 96), *GLASS), x=42, z=180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("counter_water", 24, 48), *WATER), x=42, z=184))
    return s3d.assembly("pet_aquarium_co2_cylinder_kit", *parts)
