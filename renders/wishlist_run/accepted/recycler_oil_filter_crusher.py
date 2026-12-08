"""Pneumatic workshop oil-filter crusher stand with press chamber and drain bucket."""
import sand3d as s3d

STEEL = ("steel", "#3E4246")
RED = ("painted_metal", "#A82E24")
CHROME = ("chrome", "#D0D6DC")
BUCKET = ("plastic", "#363A40")

W, D, H = 480, 480, 1020


def build():
    parts = []
    # Four-leg steel stand (480 x 480 x 420)
    for lx in (-224, 224):
        for ly in (-224, 224):
            parts.append(s3d.at(s3d.material(s3d.box(f"stand_leg_{lx}_{ly}", 32, 32, 420), *STEEL), x=lx, y=ly, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stand_deck", 480, 480, 24), *STEEL), z=420))

    with s3d.facets(16):
        # Enclosed cylindrical press chamber (z=444..860)
        chamber = s3d.at(s3d.material(s3d.cylinder("press_chamber", 340, 416), *RED), z=444)
        # Top air cylinder (z=860..1020)
        air_cyl = s3d.at(s3d.material(s3d.cylinder("top_air_cylinder", 140, 160), *CHROME), z=860)
        # Lower drain bucket (z=24..220)
        bucket = s3d.at(s3d.material(s3d.cylinder("drain_bucket", 220, 196), *BUCKET), z=24)
        parts.extend([chamber, air_cyl, bucket])

    # Hinged latch door on front (-Y)
    parts.append(s3d.at(s3d.material(s3d.box("latch_door", 180, 24, 240), *STEEL), y=-174, z=540))
    parts.append(s3d.at(s3d.material(s3d.box("latch_handle", 24, 24, 60), *CHROME), x=60, y=-190, z=640))

    return s3d.assembly("recycler_oil_filter_crusher", *parts)
