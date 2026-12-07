"""Insulated retro brass and walnut-handled ice bucket with lid and tongs (185x185x225 mm)."""
import sand3d as s3d

BRASS = ("brass", "#DFB13B")
WALNUT = ("walnut", "#5A3820")
STEEL = ("chrome", "#D8DEE6")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("bucket_drum", 176, 175), *BRASS))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bucket_lid", 182, 18), *BRASS), z=175))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lid_knob", 28, 28), *WALNUT), z=193))
    parts.append(s3d.at(s3d.material(s3d.box("tong_1", 12, 6, 130), *STEEL), x=102, z=10, ry=-12))
    return s3d.assembly("lounge_ice_bucket_brass", *parts)
