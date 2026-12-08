"""Footed glass-dome pie pedestal with fluted pumpkin pie and removable cloche."""
import sand3d as s3d

CERAMIC = ("ceramic", "#E8E2D4")
PIE = ("ceramic", "#C46624")
GLASS = ("glass", "#DCEAF0")

WIDTH = 340
DEPTH = 340
HEIGHT = 320


def build():
    with s3d.facets(12):
        # Turned ceramic cake stand (z=0..120)
        foot = s3d.at(s3d.material(s3d.cylinder("pedestal_foot", 160, 24), *CERAMIC), z=0)
        stem = s3d.at(s3d.material(s3d.cylinder("pedestal_stem", 64, 68), *CERAMIC), z=24)
        plate = s3d.at(s3d.material(s3d.cylinder("pedestal_plate", WIDTH, 28), *CERAMIC), z=92)

        # Fluted ceramic pumpkin pie (z=120..200)
        pie = s3d.at(s3d.material(s3d.cylinder("pumpkin_pie", 260, 80), *PIE), z=120)

        # Removable glass dome cloche (z=120..320)
        cloche_outer = s3d.at(s3d.material(s3d.cylinder("glass_cloche", 300, 200), *GLASS), z=120)
        cloche_cut = s3d.at(s3d.cylinder("cloche_cavity", 276, 188), z=116)
        cloche = s3d.cut(cloche_outer, cloche_cut)
        s3d.joint("cloche_lift", cloche, on=s3d.bbox(plate, "+Z"), kind="prismatic", axis="Z", range=(0, 220))

    return s3d.assembly("sd_pie_tiered_stand_glass_dome_pie_pedestal", foot, stem, plate, pie, cloche)
