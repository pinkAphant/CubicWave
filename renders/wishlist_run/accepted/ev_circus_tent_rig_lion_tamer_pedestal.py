"""Stylized low-poly circus lion-tamer pedestal with star trim."""
import sand3d as s3d

BLUE = ("painted_metal", "#2658A8")
BRASS = ("brass", "#D8AE42")
RUBBER = ("rubber", "#22252A")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_base", 780, 60), *BRASS), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("performer_tub", 680, 540), *BLUE), z=60))
        parts.append(s3d.at(s3d.material(s3d.cylinder("non_slip_top", 700, 40), *RUBBER), z=600))
        parts.append(s3d.at(s3d.material(s3d.cylinder("star_collar", 700, 40), *BRASS), z=560))
    return s3d.assembly("ev_circus_tent_rig_lion_tamer_pedestal", *parts)
