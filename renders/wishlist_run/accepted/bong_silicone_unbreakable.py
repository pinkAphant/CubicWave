"""Swirled rubber and glass unbreakable silicone beaker water pipe."""
import sand3d as s3d

RUBBER_RED = ("rubber", "#FF5238")
RUBBER_GREEN = ("rubber", "#34E860")
GLASS = ("glass", "#D4EEF4")


def build():
    parts = []
    with s3d.facets(12):
        # Suction-cup base seated at z=0
        suction_cup = s3d.at(
            s3d.material(s3d.cone("suction_cup_base", 142, 24, d2=110), *RUBBER_RED),
            z=0,
        )
        # Lower bulbous chamber
        lower_bulb = s3d.at(
            s3d.material(s3d.sphere("lower_bulb", 124), *RUBBER_RED),
            z=24,
        )
        # Upper tapered neck
        upper_neck = s3d.at(
            s3d.material(s3d.cone("upper_neck", 104, 110, d2=76), *RUBBER_GREEN),
            z=110,
        )
        # Mouthpiece collar
        mouthpiece = s3d.at(
            s3d.material(s3d.cylinder("mouthpiece_collar", 84, 36), *RUBBER_RED),
            z=220,
        )
        # Glass bowl insert
        bowl = s3d.at(
            s3d.material(s3d.cone("glass_bowl_insert", 28, 48, d2=44), *GLASS),
            x=52,
            z=140,
        )
        parts.extend([suction_cup, lower_bulb, upper_neck, mouthpiece, bowl])

    return s3d.assembly("bong_silicone_unbreakable", *parts)
