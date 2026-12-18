"""geiger_perimeter_tripwire — 260x260x680 mm ground-stake perimeter rad-spike sensor.

Pointed steel auger base (z=0..120), orange painted_metal cylindrical sensor body
(z=120..520) with a side sensor pod, folding whip antenna, and a glowing amber
warning cap on top (z=680).
"""
import sand3d as s3d

STEEL = ("steel", "#5c4030")
ORANGE = ("painted_metal", "#c65a24")
DARK = ("painted_metal", "#2e3238")
AMBER = ("light", "#ffaa22")


def build():
    with s3d.facets(12):
        # pointed auger base seated at z=0
        tip = s3d.at(s3d.cone("auger_tip", 12, 60, 0), z=0)
        shaft = s3d.at(s3d.cylinder("auger_shaft", 26, 60), z=60)
        collar = s3d.at(s3d.cylinder("base_collar", 90, 30), z=120)
        # orange sensor body z=150..520
        body = s3d.at(s3d.cylinder("sensor_body", 180, 370), z=150)
        # side sensor pod
        pod = s3d.at(s3d.cylinder("sensor_pod", 90, 120), x=90, z=300, ry=90)
        # glowing amber warning cap z=520..680
        cap = s3d.at(s3d.cylinder("warning_cap", 120, 160), z=520)
        # folding whip antenna
        ant = s3d.at(s3d.cylinder("whip_antenna", 14, 120), x=-70, y=0, z=560)
        ant_tip = s3d.at(s3d.sphere("antenna_tip", 20), x=-70, z=660)
    parts = [tip, shaft, collar, body, pod, cap, ant, ant_tip]
    for p in (tip, shaft, collar):
        s3d.material(p, *STEEL)
    for p in (body, pod):
        s3d.material(p, *ORANGE)
    s3d.material(cap, *AMBER)
    for p in (ant, ant_tip):
        s3d.material(p, *DARK)
    return s3d.assembly("geiger_perimeter_tripwire", *parts)
