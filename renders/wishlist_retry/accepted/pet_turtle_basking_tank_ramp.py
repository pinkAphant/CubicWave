"""Aquatic turtle tank with submerged water, basking dock ramp, and UV lamp."""
import sand3d as s3d

GLASS = ("glass", "#d8f2fa")
WATER = ("water", "#9be0fa")
ROCK = ("rock", "#8c8478")
LIGHT = ("light", "#ffe680")
BLACK = ("plastic", "#25282e")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("tank_floor", 680, 360, 24), *GLASS), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("tank_wall_b", 680, 24, 210), *GLASS), y=168, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("tank_wall_f", 680, 24, 210), *GLASS), y=-168, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("tank_wall_l", 24, 312, 210), *GLASS), x=-328, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("tank_wall_r", 24, 312, 210), *GLASS), x=328, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("tank_water", 628, 308, 165), *WATER), z=26))
    parts.append(s3d.at(s3d.material(s3d.box("basking_ramp", 220, 180, 24), *ROCK), x=-180, y=40, z=165, ry=-22))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_post", 24, 24, 280), *BLACK), x=280, y=140, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_arm", 140, 24, 24), *BLACK), x=220, y=140, z=290))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_head", 120, 80, 36), *LIGHT), x=160, y=140, z=260))
    return s3d.assembly("pet_turtle_basking_tank_ramp", *parts)
