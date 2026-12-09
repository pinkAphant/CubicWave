"""Recycled oak whiskey-barrel rainwater collector on wooden stand with brass spigot (580x580x940 mm)."""
import sand3d as s3d

OAK = ("oak", "#7A4824")
STEEL = ("steel", "#23262C")
BRASS = ("brass", "#D9AC3C")
WATER = ("water", "#4A7A8C")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_base", 420, 40), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("barrel_body", 520, 720), *OAK), z=40))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hoop_bot", 548, 36), *STEEL), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hoop_mid", 548, 36), *STEEL), z=400))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hoop_top", 548, 36), *STEEL), z=680))
        parts.append(s3d.at(s3d.material(s3d.cylinder("water_surface", 480, 20), *WATER), z=740))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mesh_screen", 500, 16), *STEEL), z=760))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spigot_pipe", 34, 110), *BRASS), y=-250, z=180, rx=90))
        parts.append(s3d.at(s3d.material(s3d.box("spigot_handle", 16, 16, 60), *BRASS), y=-320, z=180))
    return s3d.assembly("cozy_rain_barrel_oak_spigot", *parts)
