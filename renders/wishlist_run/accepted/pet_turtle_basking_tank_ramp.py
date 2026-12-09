"""Aquatic turtle tank with submerged water, basking dock ramp, and UV lamp: 680x360x340 mm."""
import sand3d as s3d

GLASS = ("glass", "#D8F2FA")
WATER = ("water", "#9BE0FA")
ROCK = ("rock", "#8C8478")
LAMP = ("light", "#FFE680")
BLACK = ("painted_metal", "#23262C")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("tank_floor", 680, 360, 16), *GLASS), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("tank_wall_l", 16, 360, 284), *GLASS), x=-332, z=16))
    parts.append(s3d.at(s3d.material(s3d.box("tank_wall_r", 16, 360, 284), *GLASS), x=332, z=16))
    parts.append(s3d.at(s3d.material(s3d.box("tank_wall_b", 648, 16, 284), *GLASS), y=172, z=16))
    parts.append(s3d.at(s3d.material(s3d.box("tank_water", 644, 334, 180), *WATER), z=16))
    parts.append(s3d.at(s3d.material(s3d.wedge("basking_ramp", 240, 220, 120, top=20), *ROCK), x=-180, y=-40, z=196))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_post", 24, 24, 140), *BLACK), x=280, y=140, z=16))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_arm", 24, 180, 20), *BLACK), x=280, y=60, z=156))
    parts.append(s3d.at(s3d.material(s3d.box("uv_lamp", 120, 80, 36), *LAMP), x=220, y=-20, z=140))
    return s3d.assembly("pet_turtle_basking_tank_ramp", *parts)
