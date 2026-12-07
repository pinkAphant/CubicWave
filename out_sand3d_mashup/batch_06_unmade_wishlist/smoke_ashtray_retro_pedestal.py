"""Retro 1970s chrome and orange tulip-base standing floor ashtray with spinner bowl (220x220x680 mm)."""
import sand3d as s3d

CHROME = ("chrome", "#D8DEE6")
ORANGE = ("glossy_plastic", "#EE5A24")
STEEL = ("steel", "#23262C")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cone("tulip_foot", 210, 48, 42), *ORANGE))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_tube", 34, 540), *CHROME), z=48))
        parts.append(s3d.at(s3d.material(s3d.cone("bowl_housing", 80, 68, 176), *ORANGE), z=588))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spinner_disc", 110, 6), *CHROME), z=654))
        parts.append(s3d.at(s3d.material(s3d.cylinder("push_knob", 16, 18), *STEEL), z=660))
    return s3d.assembly("smoke_ashtray_retro_pedestal", *parts)
