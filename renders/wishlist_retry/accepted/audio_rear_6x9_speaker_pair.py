"""Pair of 6x9-inch 3-way coaxial car speakers seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#282C30")
CONE = ("plastic", "#2E5896")
RUBBER = ("rubber", "#1C1F24")


def build():
    parts = []
    with s3d.facets(12):
        for idx, cx in enumerate((-120, 120)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"basket_{idx}", 240, 24), *STEEL), x=cx, z=0))
            parts.append(s3d.at(s3d.material(s3d.cone(f"cone_{idx}", 220, 44, d2=110), *CONE), x=cx, z=24))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tweeter_{idx}", 56, 28), *RUBBER), x=cx, z=68))
    return s3d.assembly("audio_rear_6x9_speaker_pair", *parts)
