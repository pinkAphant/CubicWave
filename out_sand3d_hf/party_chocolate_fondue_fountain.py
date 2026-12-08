"""Four cascading dark-chocolate curtains over a stainless heated basin."""
import sand3d as s3d

STEEL = ("brushed_steel", "#c2c8ce")
CHOCOLATE = ("oak", "#3f2718")
DARK = ("plastic", "#25201d")
WIDTH = 240
HEIGHT = 420


def build():
    parts = []
    with s3d.facets(8):
        basin_profile = s3d.poly([(0, 0), (105, 0), (120, 20), (120, 55), (108, 55), (102, 16), (0, 16)])
        parts.append(s3d.material(s3d.revolve("heated_steel_basin", basin_profile), *STEEL))
        parts.append(s3d.at(s3d.material(s3d.cylinder("central_auger_tower", 34, 350), *STEEL), z=16))
        for i, (radius, z0) in enumerate(((98, 80), (76, 165), (54, 250), (34, 350))):
            curtain = s3d.poly([(18, 0), (radius, 55), (radius, 70), (radius - 10, 70), (18, 12)])
            parts.append(s3d.at(s3d.material(s3d.revolve(f"chocolate_curtain_{i+1}", curtain), *CHOCOLATE), z=z0))
        dial = s3d.at(s3d.material(s3d.cylinder("heat_control_dial", 30, 16), *DARK), y=-104, z=24, rx=90)
        parts.append(dial)
    return s3d.assembly("party_chocolate_fondue_fountain", *parts)
