"""Sculpted ceramic skull-base novelty water pipe seated at z=0."""
import sand3d as s3d

CERAMIC = ("ceramic", "#e8e2d4")
GLASS = ("glass", "#d4eef4")
BRASS = ("brass", "#c49c42")


def build():
    parts = []
    with s3d.facets(8):
        # Sculpted ceramic skull base seated at z=0
        skull_base = s3d.at(s3d.material(s3d.cone("ceramic_skull_base", 148, 110, d2=110), *CERAMIC), z=0)
        skull_jaw = s3d.at(s3d.material(s3d.box("ceramic_skull_jaw", 88, 72, 36), *CERAMIC), y=-32, z=48)
        parts.extend([skull_base, skull_jaw])

        # Glass rising neck tube seated atop skull base
        neck = s3d.at(s3d.material(s3d.tube("glass_neck", 56, 38, 220), *GLASS), z=110)
        parts.append(neck)

        # Brass downstem connecting skull base to glass neck
        downstem = s3d.at(s3d.material(s3d.cylinder("brass_downstem", 16, 110), *BRASS), z=100)
        parts.append(downstem)

    return s3d.assembly("bong_skull_base", *parts)
