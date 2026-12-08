"""Bright festival water-refill tower with four chrome spigots."""
import sand3d as s3d

CYAN = ("painted_metal", "#38BDF8")
CHROME = ("chrome", "#DCE2E8")
DARK = ("painted_metal", "#1E293B")
WHITE = ("painted_metal", "#F8FAFC")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("station_plinth", 520, 80), *DARK))
        parts.append(s3d.at(s3d.material(s3d.cylinder("water_column", 340, 1240), *CYAN), z=80))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drip_grate", 420, 30), *CHROME), z=80))
        for i, (x, y) in enumerate(((0, -190), (0, 190), (-190, 0), (190, 0))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"filler_spigot_{i}", 44, 100), *CHROME), x=x, y=y, z=1050))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"push_button_{i}", 50, 20), *DARK), x=x, y=y, z=1150))
        parts.append(s3d.at(s3d.material(s3d.box("free_water_cube", 420, 420, 200), *WHITE), z=1320))
    return s3d.assembly("fest_water_bottle_refill_totem", *parts)
