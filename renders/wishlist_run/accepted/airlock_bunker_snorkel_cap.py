"""Surface-protruding mushroom bunker air-intake snorkel seated at z=0."""
import sand3d as s3d

CONCRETE = ("concrete", "#8D8C87")
STEEL = ("steel", "#5C4030")
HOOD = ("painted_metal", "#4C583E")
MESH = ("steel", "#3A3E42")


def build():
    parts = []
    with s3d.facets(18):
        # Concrete collar pad (580 x 580 x 120 at z=0)
        pad = s3d.at(s3d.material(s3d.box("collar_pad", 580, 580, 120), *CONCRETE), z=0)
        parts.append(pad)

        # 280 mm steel riser pipe (z=120..1080)
        riser = s3d.at(s3d.material(s3d.cylinder("riser_pipe", 280, 960), *STEEL), z=120)
        parts.append(riser)

        # Overhanging mushroom rain-hood (z=1080..1350)
        hood_skirt = s3d.at(s3d.material(s3d.cylinder("rain_hood_skirt", 520, 120), *HOOD), z=1080)
        hood_cap = s3d.at(s3d.material(s3d.cone("rain_hood_cap", 520, 150, d2=180), *HOOD), z=1200)
        parts.extend([hood_skirt, hood_cap])

        # Wire mesh skirt ring around riser base
        mesh_ring = s3d.at(s3d.material(s3d.tube("mesh_skirt_ring", 340, 300, 220), *MESH), z=120)
        parts.append(mesh_ring)

    return s3d.assembly("airlock_bunker_snorkel_cap", *parts)
