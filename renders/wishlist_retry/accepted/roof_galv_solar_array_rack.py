"""Ballasted rooftop galvanized dual-panel solar array."""
import sand3d as s3d

GALV = ("brushed_steel", "#9aa2a8")
IRON = ("steel", "#363a40")
CELL = ("glass", "#18242e")


def build():
    parts = []
    for x in (-420, 420):
        for y in (-650, 650):
            parts.append(s3d.at(s3d.material(s3d.box(f"ballast_{x}_{y}", 110, 100, 120), *GALV), x=x, y=y, z=0))
    for x in (-420, 420):
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_{x}", 40, 1400, 40), *GALV), x=x, z=120))
    for y in (-650, 0, 650):
        parts.append(s3d.at(s3d.material(s3d.box(f"cross_rail_{y}", 950, 40, 40), *GALV), y=y, z=160))
    for x in (-235, 235):
        parts.append(s3d.at(s3d.material(s3d.box(f"array_frame_{x}", 450, 1400, 40), *IRON), x=x, z=200))
        parts.append(s3d.at(s3d.material(s3d.box(f"solar_panel_{x}", 430, 1380, 20), *CELL), x=x, z=240))
    return s3d.assembly("roof_galv_solar_array_rack", *parts)
