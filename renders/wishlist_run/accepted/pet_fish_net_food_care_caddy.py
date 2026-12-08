"""Aquarium maintenance caddy holding flake food jar, water conditioner bottle, and fish net."""
import sand3d as s3d

TOTE = ("plastic", "#23262C")
JAR = ("glass", "#D8F0F8")
FLAKE = ("plastic", "#E86A28")
COND = ("plastic", "#2878C8")
CAP = ("plastic", "#F4F6FA")
NET = ("fabric", "#24A848")
HANDLE = ("plastic", "#E84848")


def build():
    parts = []
    # Open-top tote caddy (240 x 160 x 110)
    tote_outer = s3d.at(s3d.material(s3d.box("caddy_tote", 240, 160, 110), *TOTE), z=0)
    tote_cut = s3d.at(s3d.box("caddy_cut", 216, 136, 96), z=14)
    parts.append(s3d.cut(tote_outer, tote_cut))

    # Colorful flake food jar & water conditioner bottle inside tote
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("flake_jar", 76, 140), *JAR), x=-64, y=0, z=14))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flake_contents", 66, 96), *FLAKE), x=-64, y=0, z=14))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flake_cap", 78, 22), *CAP), x=-64, y=0, z=154))

        parts.append(s3d.at(s3d.material(s3d.cylinder("cond_bottle", 68, 160), *COND), x=56, y=0, z=14))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cond_cap", 44, 26), *CAP), x=56, y=0, z=174))

    # Leaning fish net handle + mesh hoop rising to z=260
    parts.append(s3d.at(s3d.material(s3d.box("net_handle", 18, 18, 180), *HANDLE), x=0, y=56, z=14, rx=-18))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.torus("net_hoop", 96, 14), *NET), x=0, y=42, z=204, rx=-18))
        parts.append(s3d.at(s3d.material(s3d.cylinder("net_mesh", 84, 10), *NET), x=0, y=42, z=199, rx=-18))

    return s3d.assembly("pet_fish_net_food_care_caddy", *parts)
