"""Classic amber prescription vial with label and child-lock cap."""
import sand3d as s3d

AMBER = ("plastic", "#C96B1B")
WHITE = ("plastic", "#F2F4F6")
LABEL = ("plastic", "#F2F4F6")
DIAMETER = 48
HEIGHT = 96


def build():
    with s3d.facets(20):
        body = s3d.at(s3d.material(s3d.cylinder("amber_vial_body", 46, 72), *AMBER), z=0)
        shoulder = s3d.at(s3d.material(s3d.cone("vial_shoulder", 46, 10, d2=34), *AMBER), z=72)
    with s3d.facets(12):
        label = s3d.at(s3d.material(s3d.cylinder("wrap_label_band", 48, 26), *LABEL), z=26)
    with s3d.facets(10):
        cap = s3d.at(s3d.material(s3d.cylinder("child_lock_cap", 48, 14), *WHITE), z=82)
    return s3d.assembly("rx_bottle_amber_cap", body, shoulder, label, cap)
