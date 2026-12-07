"""Monitoring-probe instrumented biohazard waste barrel (680x680x1260mm)."""
import sand3d as s3d

DRUM = ("painted_metal", "#D6A626")
BAND = ("painted_metal", "#282C30")
STEEL = ("steel", "#34383E")
WOOD = ("pine", "#8A6C48")
GLOW = ("light", "#5EFF42")


def build():
    parts = []
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_body", 580, 900), *DRUM), z=0))
        parts.append(s3d.at(s3d.material(s3d.torus("band_mid", 588, 34), *BAND), z=440))
        parts.append(s3d.at(s3d.material(s3d.cylinder("probe_stem", 48, 340), *STEEL), z=900))
        parts.append(s3d.at(s3d.material(s3d.sphere("probe_beacon", 110), *GLOW), z=1150))
    return s3d.assembly("radiation_barrel_geiger_probe", *parts)
