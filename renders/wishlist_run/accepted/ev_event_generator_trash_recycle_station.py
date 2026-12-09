"""Triple-bin festival sorting station with pitched rain-hood (1650x640x1180 mm)."""
import sand3d as s3d

GREEN = ("painted_metal", "#2E8848")
DARK = ("painted_metal", "#23282D")
STEEL = ("steel", "#AEB6BE")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_frame", 1650, 640, 80), *DARK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("bin_body", 1590, 580, 820), *GREEN), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("hood_roof", 1650, 640, 60), *DARK), z=900))
    with s3d.facets(12):
        for i, bx in enumerate((-520, 0, 520)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"slot_{i}", 220, 260), *DARK), x=bx, z=900))
    return s3d.assembly("ev_event_generator_trash_recycle_station", *parts)
