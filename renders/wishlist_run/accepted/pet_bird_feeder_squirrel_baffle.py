"""Pole-mounted tube bird feeder with dome squirrel baffle (420x420x1680 mm)."""
import sand3d as s3d

STEEL = ("steel", "#23262C")
BAFFLE = ("glass", "#23262C")
TUBE = ("glass", "#E6F4FA")
SEED = ("oak", "#C6935A")
CAP = ("painted_metal", "#1F6B38")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("pole_base", 220, 40), *STEEL))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ground_pole", 48, 1500), *STEEL), z=40))
        parts.append(s3d.at(s3d.material(s3d.dome("squirrel_baffle", 420, 120), *BAFFLE), z=1000))
        parts.append(s3d.at(s3d.material(s3d.tube("seed_tube", 160, 130, 420), *TUBE), z=1120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("seed_column", 120, 380), *SEED), z=1120))
        parts.append(s3d.at(s3d.material(s3d.cone("feeder_cap", 200, 140, d2=40), *CAP), z=1540))
    return s3d.assembly("pet_bird_feeder_squirrel_baffle", *parts)
