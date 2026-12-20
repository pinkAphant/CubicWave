"""Triple-bin festival recycling station with pitched rain hood."""
import sand3d as s3d

GREEN = ("painted_metal", "#2E8848")
DARK = ("painted_metal", "#20282E")
STEEL = ("brushed_steel", "#B8C2CC")
BLUE = ("painted_metal", "#3178B8")
AMBER = ("painted_metal", "#D89838")

W, D, H = 1650, 640, 1180


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_plinth", W, D, 80), *DARK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("station_body", W, 520, 880), *GREEN), y=60, z=80))
    # Pitched rain hood: ridge runs along X at the rear (y=+320), sloping down to the front.
    with s3d.facets(8):
        hood = s3d.extrude("rain_hood", s3d.poly([(-320, 0), (320, 120), (320, 160), (-320, 40)]), W)
    parts.append(s3d.at(s3d.material(hood, *DARK), z=960))
    # Three sorting apertures on the front face.
    for i, (xc, mat) in enumerate(((0, DARK), (-520, BLUE), (520, AMBER))):
        parts.append(s3d.at(s3d.material(s3d.box(f"slot_{i}", 320, 30, 220), *mat), x=xc, y=-215, z=620))
    # Rear service doors.
    for i, xc in enumerate((-400, 400)):
        parts.append(s3d.at(s3d.material(s3d.box(f"rear_door_{i}", 340, 20, 560), *DARK), x=xc, y=330, z=180))
        parts.append(s3d.at(s3d.material(s3d.box(f"rear_handle_{i}", 20, 30, 120), *STEEL), x=xc + 120, y=345, z=460))
    return s3d.assembly("ev_event_generator_trash_recycle_station", *parts)
