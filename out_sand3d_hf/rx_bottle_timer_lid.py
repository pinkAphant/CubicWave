"""Smart amber pill bottle with oversized digital timer cap."""
import sand3d as s3d

AMBER = ("plastic", "#C96B1B")
WHITE = ("plastic", "#EAEEF2")
SCREEN = ("plastic", "#17252A")
GREEN = ("light", "#42D96B")
DIAMETER = 52
HEIGHT = 108


def build():
    with s3d.facets(20):
        body = s3d.at(s3d.material(s3d.cylinder("smart_bottle_body", 50, 76), *AMBER), z=0)
        shoulder = s3d.at(s3d.material(s3d.cone("smart_bottle_shoulder", 50, 8, d2=38), *AMBER), z=76)
    with s3d.facets(12):
        cap = s3d.at(s3d.material(s3d.cylinder("digital_timer_cap", 52, 24), *WHITE), z=84)
    hours = s3d.at(s3d.material(s3d.box("elapsed_hours_readout", 22, 10, 10), *GREEN), x=-5, y=-21, z=91)
    colon = s3d.at(s3d.material(s3d.box("timer_status_mark", 10, 10, 10), *GREEN), x=12, y=-21, z=91)
    return s3d.assembly("rx_bottle_timer_lid", body, shoulder, cap, hours, colon)
