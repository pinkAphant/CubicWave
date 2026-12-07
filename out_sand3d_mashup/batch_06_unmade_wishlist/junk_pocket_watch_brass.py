"""Antique brass pocket watch with winding crown, bow ring, and dial face (60x20x78 mm)."""
import sand3d as s3d

BRASS = ("brass", "#D9AC3C")
DIAL = ("ceramic", "#F6F2E8")
HAND = ("steel", "#1E2024")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("watch_case", 56, 16), *BRASS))
        parts.append(s3d.at(s3d.material(s3d.cylinder("watch_dial", 46, 3), *DIAL), z=14))
        parts.append(s3d.at(s3d.material(s3d.cylinder("watch_crown", 10, 12), *BRASS), y=32, z=8, rx=-90))
        parts.append(s3d.at(s3d.material(s3d.torus("watch_bow", 18, 4), *BRASS), y=42, z=6))
    parts.append(s3d.at(s3d.material(s3d.box("hour_hand", 3, 14, 3), *HAND), y=4, z=16))
    parts.append(s3d.at(s3d.material(s3d.box("min_hand", 18, 3, 3), *HAND), x=7, z=16))
    return s3d.assembly("junk_pocket_watch_brass", *parts)
