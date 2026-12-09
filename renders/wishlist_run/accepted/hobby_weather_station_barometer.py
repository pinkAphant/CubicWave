"""Traditional brass-and-mahogany desk weather station with barometer, hygrometer, and thermometer."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3820")
BRASS = ("brass", "#E0B43E")
CERAMIC = ("ceramic", "#F6F2E8")
RED = ("painted_metal", "#C82824")
BLUE = ("painted_metal", "#2864A8")


def build():
    parts = []
    # Arched walnut plinth base (180 x 95 x 220 mm)
    plinth = s3d.at(s3d.material(s3d.box("walnut_plinth", 180, 95, 24), *WALNUT), z=0)
    back_arch = s3d.at(s3d.material(s3d.box("walnut_back_arch", 180, 24, 196), *WALNUT), y=35, z=24)
    parts.extend([plinth, back_arch])

    # 3 brass bezel dials with ceramic faces
    with s3d.facets(8):
        for idx, (dx, dname, needle_mat) in enumerate([
            (-52, "barometer", RED),
            (0, "hygrometer", BLUE),
            (52, "thermometer", RED),
        ]):
            bezel = s3d.at(
                s3d.material(s3d.cylinder(f"brass_bezel_{dname}", 56, 16), *BRASS),
                x=dx, y=22, z=115, rx=90,
            )
            face = s3d.at(
                s3d.material(s3d.cylinder(f"ceramic_face_{dname}", 46, 10), *CERAMIC),
                x=dx, y=8, z=115, rx=90,
            )
            needle = s3d.at(
                s3d.material(s3d.box(f"dial_needle_{dname}", 4, 6, 20), *needle_mat),
                x=dx, y=2, z=115,
            )
            parts.extend([bezel, face, needle])

    return s3d.assembly("hobby_weather_station_barometer", *parts)
