"""Stylized low-poly circus performer tub with brass star trim."""
import sand3d as s3d

BLUE = ("painted_metal", "#2658A8")
BRASS = ("brass", "#D8AE42")
RUBBER = ("rubber", "#22252A")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_collar", 320, 60), *BRASS), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("performer_tub", 280, 520), *BLUE), z=60))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_crown", 340, 60), *BRASS), z=580))
        parts.append(s3d.at(s3d.material(s3d.cylinder("non_slip_top", 300, 80), *RUBBER), z=640))
    return s3d.assembly("ev_circus_tent_rig_lion_tamer_pedestal", *parts)
