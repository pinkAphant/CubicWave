"""Aquarium maintenance caddy holding flake food jar, water conditioner bottle, and fish net."""
import sand3d as s3d

TOTE = ("plastic", "#23262C")
JAR = ("glass", "#D8F0F8")
FLAKE = ("plastic", "#E85828")
COND = ("plastic", "#2878C8")
CAP = ("plastic", "#F4F6FA")
NET = ("fabric", "#24A848")
HANDLE = ("plastic", "#E8B828")


def build():
    parts = []
    # Open-top tote caddy (240 x 160 x 110)
    parts.append(s3d.at(s3d.material(s3d.box("caddy_floor", 240, 160, 12), *TOTE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("caddy_wall_f", 240, 12, 98), *TOTE), y=-74, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("caddy_wall_b", 240, 12, 98), *TOTE), y=74, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("caddy_wall_l", 12, 136, 98), *TOTE), x=-114, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("caddy_wall_r", 12, 136, 98), *TOTE), x=114, z=12))

    # Colorful flake food jar & water conditioner bottle inside tote
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("flake_jar", 64, 110), *JAR), x=-56, y=10, z=12))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flake_lid", 68, 16), *FLAKE), x=-56, y=10, z=122))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cond_bottle", 56, 140), *COND), x=24, y=10, z=12))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cond_cap", 36, 20), *CAP), x=24, y=10, z=152))

    # Fish net resting across the top of the caddy (z = 110..260)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.torus("net_hoop", 110, 10), *HANDLE), x=64, y=-10, z=150, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("net_handle", 18, 18, 110), *HANDLE), x=64, y=-10, z=42))
    parts.append(s3d.at(s3d.material(s3d.box("net_mesh_bag", 76, 12, 76), *NET), x=64, y=-10, z=112))

    return s3d.assembly("pet_fish_net_food_care_caddy", *parts)
