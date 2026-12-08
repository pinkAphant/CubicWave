"""Circular steel ash tray with upright brass spike holding a spiral bark coil."""
import sand3d as s3d

STEEL = ("steel", "#3C4248")
BRASS = ("brass", "#C49C42")
BARK = ("bark", "#5C442C")


def build():
    with s3d.facets(12):
        tray = s3d.at(s3d.material(s3d.cylinder("ash_tray", 138, 14), *STEEL), z=0)
        spike = s3d.at(s3d.material(s3d.cone("brass_spike", 14, 82, d2=4), *BRASS), z=14)
    with s3d.facets(6):
        coil = s3d.at(s3d.material(s3d.torus("spiral_coil", 96, 10), *BARK), z=48)
    return s3d.assembly("incense_spiral_coil_stand", tray, spike, coil)
