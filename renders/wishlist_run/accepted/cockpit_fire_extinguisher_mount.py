"""Rollbar-mount automotive fire extinguisher with brass valve and horn."""
import sand3d as s3d

BOTTLE = ("painted_metal", "#C82824")
BRASS = ("brass", "#D4A83C")
ALU = ("aluminium", "#C4CCD2")

WIDTH = 140
DEPTH = 140
HEIGHT = 380


def build():
    with s3d.facets(12):
        base_ring = s3d.at(s3d.material(s3d.cylinder("extinguisher_base_ring", 124, 16), *BOTTLE), z=0)
        bottle = s3d.at(s3d.material(s3d.cylinder("pressurized_bottle", 120, 240), *BOTTLE), z=16)
        dome = s3d.at(s3d.material(s3d.dome("bottle_top_dome", 120, 48), *BOTTLE), z=256)
        valve = s3d.at(s3d.material(s3d.cylinder("brass_trigger_valve", 44, 48), *BRASS), z=304)
        horn = s3d.at(s3d.material(s3d.cone("horn_nozzle", 24, 100, d2=56), *BOTTLE), x=40, z=320, ry=90)
        band = s3d.at(s3d.material(s3d.tube("quick_release_band", 132, 120, 24), *ALU), z=180)

    return s3d.assembly(
        "cockpit_fire_extinguisher_mount",
        base_ring, bottle, dome, valve, horn, band,
    )
