"""Towable diesel generator trailer with telescoping mast and four floodlights."""
import sand3d as s3d

ORANGE = ("painted_metal", "#e88820")
STEEL = ("steel", "#c4ccd4")
LIGHT = ("light", "#f4f8ff")
DARK = ("painted_metal", "#25282c")
RUBBER = ("rubber", "#181a1d")

WIDTH = 1350
DEPTH = 2150
HEIGHT = 2950


def build():
    parts = []
    with s3d.facets(12):
        for i, (x, y) in enumerate(((-525, -650), (525, -650), (-525, 650), (525, 650))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"trailer_wheel_{i}", 300, 100), *RUBBER), x=x, y=y, z=150, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("trailer_chassis", 1350, 2150, 180), *ORANGE), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("generator_enclosure", 1120, 1500, 1050), *ORANGE), z=400))
    parts.append(s3d.at(s3d.material(s3d.box("vent_grille", 920, 20, 650), *DARK), y=-755, z=600))
    parts.append(s3d.at(s3d.material(s3d.box("tow_drawbar", 120, 500, 100), *DARK), y=-1000, z=260))
    parts.append(s3d.at(s3d.material(s3d.box("mast_foot", 260, 260, 100), *STEEL), z=1450))
    parts.append(s3d.at(s3d.material(s3d.box("telescoping_mast", 120, 120, 1100), *STEEL), z=1550))
    parts.append(s3d.at(s3d.material(s3d.box("floodlight_crossbar", 1120, 100, 80), *STEEL), z=2650))
    for i, x in enumerate((-420, -140, 140, 420)):
        parts.append(s3d.at(s3d.material(s3d.box(f"floodlight_{i}", 220, 100, 220), *LIGHT), x=x, y=-60, z=2730))
    return s3d.assembly("ev_event_generator_mobile_light_tower", *parts)
