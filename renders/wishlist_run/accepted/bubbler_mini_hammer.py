"""Compact hammer-style glass tabletop bubbler seated at z=0."""
import sand3d as s3d

GLASS = ("glass", "#b8e4f0")
CERAMIC = ("ceramic", "#e8842c")


def build():
    parts = []
    with s3d.facets(12):
        # Flat chamber base seated at z=0
        chamber = s3d.at(
            s3d.material(s3d.cylinder("chamber_base", 68, 72), *GLASS),
            x=-37,
            z=0,
        )
        # Horizontal glass stem connecting chamber to bowl
        stem = s3d.at(
            s3d.material(s3d.cylinder("horizontal_stem", 24, 72), *GLASS),
            x=-37,
            y=0,
            z=48,
            ry=90,
        )
        # Fumed ceramic bowl seated on stem end
        bowl = s3d.at(
            s3d.material(s3d.cone("ceramic_bowl", 24, 34, d2=42), *CERAMIC),
            x=35,
            y=0,
            z=48,
        )
        parts.extend([chamber, stem, bowl])
    return s3d.assembly("bubbler_mini_hammer", *parts)
