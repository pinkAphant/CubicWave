"""5-gallon orange insulated water cooler jug with screw lid, bail handle, and spigot."""
import sand3d as s3d

ORANGE = ("plastic", "#E86824")
CREAM = ("plastic", "#EAE8E0")
WHITE = ("plastic", "#F4F4F0")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("jug_barrel", 340, 360), *ORANGE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("screw_lid", 180, 48), *CREAM), z=360))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spigot_body", 44, 60), *WHITE), y=-150, z=120, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spigot_nozzle", 24, 48), *WHITE), y=-200, z=120, rx=90))
        parts.append(s3d.at(s3d.material(s3d.box("bail_handle", 220, 24, 24), *CREAM), z=456))
        parts.append(s3d.at(s3d.material(s3d.box("bail_post_l", 24, 24, 96), *CREAM), x=-98, z=360))
        parts.append(s3d.at(s3d.material(s3d.box("bail_post_r", 24, 24, 96), *CREAM), x=98, z=360))
    return s3d.assembly("roadtrip_igloo_water_jug_5gal", *parts)
