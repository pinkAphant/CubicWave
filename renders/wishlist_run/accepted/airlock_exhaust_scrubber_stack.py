"""Vertical wet-scrubber bunker exhaust stack with mist-eliminator elbow."""
import sand3d as s3d

OLIVE = ("painted_metal", "#546046")
STEEL = ("brushed_steel", "#969CA2")
DARK = ("steel", "#2A2E33")

WIDTH = 740
DEPTH = 740
HEIGHT = 2250


def build():
    parts = []
    with s3d.facets(18):
        skirt = s3d.at(s3d.material(s3d.cylinder("bolted_skirt", 740, 60), *DARK), z=0)
        tower = s3d.at(s3d.material(s3d.cylinder("scrubber_tower", 620, 1920), *OLIVE), z=60)
        cap = s3d.at(s3d.material(s3d.cone("rain_cap_cone", 740, 270, d2=60), *STEEL), z=1980)
        parts.extend([skirt, tower, cap])

    # Side mist-eliminator elbow pipe
    elbow_v = s3d.at(s3d.material(s3d.cylinder("elbow_riser", 140, 1400), *STEEL), x=290, y=0, z=420)
    elbow_h = s3d.at(s3d.material(s3d.cylinder("elbow_cross", 140, 320), *STEEL), x=180, y=0, z=1680, ry=90)
    parts.extend([elbow_v, elbow_h])

    return s3d.assembly("airlock_exhaust_scrubber_stack", *parts)
