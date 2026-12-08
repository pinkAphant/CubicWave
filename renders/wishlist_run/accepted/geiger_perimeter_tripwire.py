"""geiger_perimeter_tripwire — 260x260x680 mm ground-stake perimeter rad-spike sensor.

Pointed steel auger base, orange painted_metal sensor body, folding whip antenna,
and a glowing amber warning cap.
"""
import sand3d as s3d

STEEL = ("steel", "#5C4030")
ORANGE = ("painted_metal", "#C65A24")
AMBER = ("light", "#FFAA22")


def build():
    with s3d.facets(12):
        auger = s3d.at(s3d.material(s3d.cone("auger_base", 12, 120, d2=120), *STEEL), z=0)
        body = s3d.at(s3d.material(s3d.cylinder("sensor_body", 180, 380), *ORANGE), z=120)
        cap = s3d.at(s3d.material(s3d.cylinder("warning_cap", 120, 60), *AMBER), z=500)
        collar = s3d.at(s3d.material(s3d.cylinder("cap_collar", 140, 20), *STEEL), z=480)
        antenna = s3d.at(s3d.material(s3d.cylinder("whip_antenna", 12, 160), *STEEL), x=70, z=520)
    return s3d.assembly("geiger_perimeter_tripwire", auger, body, cap, collar, antenna)
