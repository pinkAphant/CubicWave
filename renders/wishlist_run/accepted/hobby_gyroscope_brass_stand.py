"""Precision machined brass gyroscope spinning on a conical pedestal (110x110x145 mm)."""
import sand3d as s3d

BRASS = ("brass", "#E0B43E")
CHROME = ("chrome", "#DCE2E8")
STEEL = ("steel", "#23262C")


def build():
    with s3d.facets(8):
        # Steel pedestal cup seated at z=0
        cup = s3d.at(s3d.material(s3d.cone("pedestal_cup", 110, 24, d2=44), *STEEL), z=0)
        # Brass conical pedestal stem
        stem = s3d.at(s3d.material(s3d.cone("pedestal_stem", 44, 46, d2=18), *BRASS), z=24)
        # Chrome axle pin
        axle = s3d.at(s3d.material(s3d.cylinder("chrome_axle", 10, 75), *CHROME), z=70)
        # Heavy brass flywheel rotor (torus)
        rotor = s3d.at(s3d.material(s3d.torus("flywheel_rotor", 84, 16), *BRASS), z=101)
        # Brass gimbal outer ring
        gimbal = s3d.at(s3d.material(s3d.torus("gimbal_ring", 104, 8), *BRASS), z=97)

    return s3d.assembly("hobby_gyroscope_brass_stand", cup, stem, axle, rotor, gimbal)
