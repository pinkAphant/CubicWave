"""Brushed-aluminum planted-tank CO2 pressurized cylinder with dual-gauge regulator."""
import sand3d as s3d

ALU = ("aluminium", "#C8D0D8")
BRASS = ("brass", "#D9AC3C")
DIAL = ("ceramic", "#F4F6F8")
GLASS = ("glass", "#D8EEF2")
WATER = ("water", "#88C8E8")

TANK_D = 140
TANK_H = 460


def build():
    parts = []
    with s3d.facets(12):
        # Brushed-aluminum pressurized CO2 cylinder seated at z=0
        tank = s3d.at(s3d.material(s3d.cylinder("co2_tank", TANK_D, TANK_H - 24), *ALU), z=0)
        dome = s3d.at(s3d.material(s3d.dome("tank_top_dome", TANK_D, 24), *ALU), z=TANK_H - 24)
        foot_ring = s3d.at(s3d.material(s3d.torus("tank_foot_ring", TANK_D, 14), *ALU), z=7)
        parts.extend([tank, dome, foot_ring])

    # Brass regulator body + twin pressure dials + bubble counter
    reg_body = s3d.at(s3d.material(s3d.box("regulator_body", 56, 48, 48), *BRASS), y=-62, z=340)
    with s3d.facets(8):
        dial_l = s3d.at(s3d.material(s3d.cylinder("pressure_dial_l", 44, 20), *DIAL), x=-34, y=-62, z=364, ry=90)
        dial_r = s3d.at(s3d.material(s3d.cylinder("pressure_dial_r", 44, 20), *DIAL), x=34, y=-62, z=364, ry=-90)
        counter = s3d.at(s3d.material(s3d.cylinder("bubble_counter", 36, 90), *GLASS), x=48, y=-34, z=240)
        counter_water = s3d.at(s3d.material(s3d.cylinder("counter_water", 28, 44), *WATER), x=48, y=-34, z=244)
        parts.extend([reg_body, dial_l, dial_r, counter, counter_water])

    return s3d.assembly("pet_aquarium_co2_cylinder_kit", *parts)
