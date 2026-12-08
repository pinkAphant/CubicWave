"""station_tire_pressure_gauge_post — 280x280x1280 mm vintage dial tire-inflation post."""
import sand3d as s3d

RED = ("painted_metal", "#C82824")
CHROME = ("chrome", "#CFD6DC")
DIAL = ("painted_metal", "#F2EFE4")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("pedestal_base", 280, 60), *RED))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_column", 120, 960), *RED), z=60))
        parts.append(s3d.at(s3d.material(s3d.cylinder("gauge_housing", 220, 120), *CHROME), z=1020))
        parts.append(s3d.at(s3d.material(s3d.cylinder("gauge_face", 180, 14), *DIAL), z=1136))
        parts.append(s3d.at(s3d.material(s3d.cylinder("gauge_needle", 16, 70), *BRASS), z=1146))
    parts.append(s3d.at(s3d.material(s3d.box("hose_nozzle", 40, 40, 120), *CHROME), x=100, z=900))
    return s3d.assembly("station_tire_pressure_gauge_post", *parts)
