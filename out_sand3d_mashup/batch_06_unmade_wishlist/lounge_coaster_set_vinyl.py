"""Retro vinyl-record coaster holder with four grooved record coasters (112x112x38 mm)."""
import sand3d as s3d

HOLDER = ("walnut", "#4E301B")
VINYL = ("glossy_plastic", "#181A1E")
LABEL = ("plastic", "#D42626")


def build():
    parts = [s3d.chamfer(s3d.material(s3d.box("vinyl_rack", 110, 110, 10), *HOLDER), 2)]
    with s3d.facets(12):
        for i in range(4):
            z0 = 10 + i * 6
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"record_{i}", 98, 4), *VINYL), z=z0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"label_{i}", 34, 5), *LABEL), z=z0))
    return s3d.assembly("lounge_coaster_set_vinyl", *parts)
