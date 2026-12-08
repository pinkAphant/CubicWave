"""Tabletop painted-metal smoke-filled bubble machine with chrome nozzle and smoke plume."""
import sand3d as s3d

METAL = ("painted_metal", "#384452")
CHROME = ("chrome", "#b8c0c8")
SMOKE = ("smoke", "#dce4ec")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("bubble_base", 140, 48), *METAL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bubble_neck", 64, 110), *METAL), z=48))
        parts.append(s3d.at(s3d.material(s3d.cylinder("chrome_nozzle", 48, 48), *CHROME), z=158))
        parts.append(s3d.at(s3d.material(s3d.sphere("smoke_plume", 180), *SMOKE), z=100))
    return s3d.assembly("fx_smoke_bubble_dome", *parts)
