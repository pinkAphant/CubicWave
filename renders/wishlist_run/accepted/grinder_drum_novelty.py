"""Revolver-cylinder `steel` (#383d43) novelty grinder seated at z=0 with six-chamber top cap and `brass` (#c49c42) center pin."""
import sand3d as s3d

STEEL = ("steel", "#383D43")
BRASS = ("brass", "#C49C42")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_body", 68, 44), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("chamber_cap", 68, 10), *STEEL), z=44))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_pin", 12, 8), *BRASS), z=54))
    return s3d.assembly("grinder_drum_novelty", *parts)
